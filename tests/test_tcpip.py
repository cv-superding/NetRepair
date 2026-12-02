"""离线回归：仅模拟系统返回，不运行 netsh、不修改网络配置。"""
import unittest
from unittest.mock import patch

from netfix import engine
from netfix.sysutil import CmdResult


def result(code=0, output="完成!", timeout=False):
    return CmdResult("netsh int ip reset", code, output, timeout)


class NetshResultTests(unittest.TestCase):
    def normalize(self, cmd):
        return engine._netsh_reset_result(cmd, "IP 协议栈已重置")

    def test_chinese_nonzero_completed_compatibility(self):
        self.assertTrue(self.normalize(result(1, "正在重置 接口，完成!\n重新启动计算机来完成此操作。")).ok)

    def test_english_nonzero_ok_compatibility(self):
        self.assertTrue(self.normalize(result(1, "Resetting Interface, OK!\nRestart the computer to complete this action.")).ok)

    def test_chinese_access_denied_not_hidden_by_completed(self):
        cmd = self.normalize(result(1, "正在重置 接口，完成!\n拒绝访问。"))
        self.assertFalse(cmd.ok)
        self.assertIn("拒绝访问", cmd.first_line())

    def test_access_denied_even_with_zero_exit(self):
        self.assertFalse(self.normalize(result(0, "Resetting Interface, OK!\nAccess is denied.")).ok)

    def test_chinese_failed_even_with_zero_exit(self):
        self.assertFalse(self.normalize(result(0, "正在重置 接口，完成!\n重置 路由，失败。错误代码: 5")).ok)

    def test_english_mixed_output_preserved(self):
        output = "Resetting Interface, OK!\nResetting Route, failed.\nAccess is denied."
        cmd = self.normalize(result(1, output))
        self.assertFalse(cmd.ok)
        self.assertIn("Resetting Interface, OK!", cmd.output)
        self.assertIn("Access is denied.", cmd.output)
        self.assertIn("返回码 1", cmd.output)

    def test_original_nonzero_code_remains_visible_on_compatibility_success(self):
        cmd = self.normalize(result(1, "正在重置 接口，完成!"))
        self.assertTrue(cmd.ok)
        self.assertIn("返回码 1", cmd.output)

    def test_timeout_not_rewritten_as_success(self):
        cmd = self.normalize(result(-1, "正在重置 接口，完成!", True))
        self.assertFalse(cmd.ok)
        self.assertTrue(cmd.timeout)

    def test_unknown_locale_nonzero_is_not_success(self):
        self.assertFalse(self.normalize(result(1, "Réinitialisation non confirmée")).ok)

    def test_restart_instruction_alone_is_not_completed(self):
        self.assertFalse(self.normalize(result(1, "Restart the computer to complete this action.")).ok)

    def test_regular_success(self):
        self.assertTrue(self.normalize(result(0, "确定。")).ok)


class TcpipTests(unittest.TestCase):
    def run_fix(self, commands):
        with patch.object(engine, "run_cmd", side_effect=commands) as run, \
             patch.object(engine.LOGGER, "write"), \
             patch.object(engine, "run_ps", side_effect=AssertionError("禁止实际调用 PowerShell")):
            res = engine.fix_tcpip()
        return res, run

    def test_all_success_requires_reboot(self):
        res, run = self.run_fix([result() for _ in range(5)])
        self.assertTrue(res.ok)
        self.assertTrue(res.need_reboot)
        self.assertEqual(run.call_count, 5)

    def test_secondary_reset_failure_is_not_tolerated(self):
        res, _ = self.run_fix([result(), result(1, "重置失败：设备错误"), result(), result(), result()])
        self.assertFalse(res.ok)
        self.assertFalse(res.steps[1].ok)
        self.assertTrue(res.need_reboot)
        self.assertIn("1/5", res.summary)

    def test_all_failed_does_not_claim_reboot_required(self):
        res, _ = self.run_fix([result(1, "未知错误") for _ in range(5)])
        self.assertFalse(res.ok)
        self.assertFalse(res.need_reboot)

    def test_permission_error_stops_futile_remaining_commands(self):
        res, run = self.run_fix([result(5, "请求的操作需要提升(作为管理员运行)。")])
        self.assertFalse(res.ok)
        self.assertFalse(res.need_reboot)
        self.assertEqual(run.call_count, 1)
        self.assertIn("管理员", res.summary)

    def test_partial_permission_error_still_warns_reboot(self):
        res, run = self.run_fix([result(5, "正在重置 接口，完成!\n拒绝访问。")])
        self.assertFalse(res.ok)
        self.assertTrue(res.need_reboot)
        self.assertEqual(run.call_count, 1)
        self.assertIn("拒绝访问", res.steps[0].detail)
        self.assertIn("正在重置", res.steps[0].detail)

    def test_full_command_output_in_step_not_only_first_line(self):
        text = "正在重置 接口，完成!\n正在重置 路由，失败。\n错误代码：123"
        res, _ = self.run_fix([result(1, text)] + [result() for _ in range(4)])
        self.assertIn("错误代码：123", res.steps[0].detail)


if __name__ == "__main__":
    unittest.main()
