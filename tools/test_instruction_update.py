#!/usr/bin/env python3
"""
Automated Testing for Instruction Update System

Tests the auto_update.py tool with various natural language inputs
and verifies JSON/YAML modifications are correct.
"""

import json
import sys
import subprocess
from pathlib import Path
import yaml
import shutil
from datetime import datetime


class InstructionUpdateTester:
    """Test suite for instruction update system."""

    def __init__(self, project_root):
        self.project_root = Path(project_root)
        self.instructions_dir = self.project_root / "instructions"
        self.backup_dir = self.project_root / "instructions_backup"
        self.test_results = []

    def backup_instructions(self):
        """Backup current instruction files."""
        print("💾 Backing up instruction files...")
        if self.backup_dir.exists():
            shutil.rmtree(self.backup_dir)
        shutil.copytree(self.instructions_dir, self.backup_dir)
        print(f"   ✅ Backed up to: {self.backup_dir}\n")

    def restore_instructions(self):
        """Restore instruction files from backup."""
        print("\n🔄 Restoring original instruction files...")
        if self.backup_dir.exists():
            shutil.rmtree(self.instructions_dir)
            shutil.copytree(self.backup_dir, self.instructions_dir)
            shutil.rmtree(self.backup_dir)
            print("   ✅ Restored from backup")
        else:
            print("   ⚠️ No backup found")

    def run_auto_update(self, command):
        """Run auto_update.py with given command."""
        try:
            result = subprocess.run(
                ["python", "tools/auto_update.py", command],
                cwd=self.project_root,
                capture_output=True,
                text=True,
                timeout=10
            )
            return result.returncode == 0, result.stdout, result.stderr
        except Exception as e:
            return False, "", str(e)

    def verify_json_field(self, file_path, json_path, expected_value):
        """Verify a specific field in JSON file."""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)

            # Navigate JSON path (e.g., "0.honorific_level")
            current = data
            for key in json_path.split('.'):
                if key.isdigit():
                    current = current[int(key)]
                else:
                    current = current[key]

            return current == expected_value, current
        except Exception as e:
            return False, str(e)

    def verify_yaml_field(self, file_path, key, expected_value):
        """Verify a specific field in YAML file."""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                data = yaml.safe_load(f) or {}

            actual = data.get(key)
            return actual == expected_value, actual
        except Exception as e:
            return False, str(e)

    def test_case(self, test_id, description, command, verify_func):
        """Run a single test case."""
        print(f"[{test_id}] {description}")
        print(f"   Command: \"{command}\"")

        # Run auto_update
        success, stdout, stderr = self.run_auto_update(command)

        if not success:
            print(f"   ❌ FAILED: auto_update.py returned error")
            print(f"      {stderr}")
            self.test_results.append({
                "id": test_id,
                "description": description,
                "status": "FAILED",
                "reason": "Execution error"
            })
            return False

        # Verify result
        verified, result_value = verify_func()

        if verified:
            print(f"   ✅ PASSED: {result_value}")
            self.test_results.append({
                "id": test_id,
                "description": description,
                "status": "PASSED",
                "value": result_value
            })
            return True
        else:
            print(f"   ❌ FAILED: Verification failed")
            print(f"      Got: {result_value}")
            self.test_results.append({
                "id": test_id,
                "description": description,
                "status": "FAILED",
                "reason": f"Unexpected value: {result_value}"
            })
            return False

    def run_all_tests(self):
        """Run all test cases."""
        print("=" * 60)
        print("🧪 LALA Instruction Update System - Automated Testing")
        print("=" * 60)
        print()

        # Backup original files
        self.backup_instructions()

        # Test Case 1: Set honorific to casual
        print("=" * 60)
        self.test_case(
            "TC-01",
            "Set honorific level to casual",
            "敬語を控えめにしてください",
            lambda: self.verify_json_field(
                self.instructions_dir / "characters.json",
                "0.honorific_level",
                "casual"
            )
        )

        print("\n" + "=" * 60)
        # Test Case 2: Set honorific to polite
        self.test_case(
            "TC-02",
            "Set honorific level to polite",
            "敬語を丁寧にしてください",
            lambda: self.verify_json_field(
                self.instructions_dir / "characters.json",
                "0.honorific_level",
                "polite"
            )
        )

        print("\n" + "=" * 60)
        # Test Case 3: Set honorific to very formal
        self.test_case(
            "TC-03",
            "Set honorific level to very formal",
            "敬語を非常に丁寧にしてください",
            lambda: self.verify_json_field(
                self.instructions_dir / "characters.json",
                "0.honorific_level",
                "very_formal"
            )
        )

        print("\n" + "=" * 60)
        # Test Case 4: Set emotion to subtle
        self.test_case(
            "TC-04",
            "Set emotion style to subtle",
            "感情表現を抑えめにしてください",
            lambda: self.verify_json_field(
                self.instructions_dir / "characters.json",
                "0.emotion_style",
                "subtle"
            )
        )

        print("\n" + "=" * 60)
        # Test Case 5: Set emotion to expressive
        self.test_case(
            "TC-05",
            "Set emotion style to expressive",
            "感情表現を豊かにしてください",
            lambda: self.verify_json_field(
                self.instructions_dir / "characters.json",
                "0.emotion_style",
                "expressive"
            )
        )

        print("\n" + "=" * 60)
        # Test Case 6: Set emotion to exaggerated
        self.test_case(
            "TC-06",
            "Set emotion style to exaggerated",
            "感情表現を大げさにしてください",
            lambda: self.verify_json_field(
                self.instructions_dir / "characters.json",
                "0.emotion_style",
                "exaggerated"
            )
        )

        print("\n" + "=" * 60)
        # Test Case 7: Add cultural term
        self.test_case(
            "TC-07",
            "Add cultural term to glossary",
            "先輩をsenpaiと訳してください",
            lambda: self.verify_yaml_field(
                self.instructions_dir / "glossary.yaml",
                "先輩",
                "senpai"
            )
        )

        print("\n" + "=" * 60)
        # Test Case 8: Update cultural term
        self.test_case(
            "TC-08",
            "Update cultural term in glossary",
            "先輩をseniorと訳してください",
            lambda: self.verify_yaml_field(
                self.instructions_dir / "glossary.yaml",
                "先輩",
                "senior"
            )
        )

        # Restore original files
        print("\n" + "=" * 60)
        self.restore_instructions()

    def generate_report(self):
        """Generate test report."""
        print("\n" + "=" * 60)
        print("📊 TEST SUMMARY")
        print("=" * 60)

        total = len(self.test_results)
        passed = sum(1 for r in self.test_results if r["status"] == "PASSED")
        failed = total - passed

        print(f"\nTotal Tests: {total}")
        print(f"✅ Passed: {passed}")
        print(f"❌ Failed: {failed}")
        print(f"Success Rate: {(passed/total*100):.1f}%\n")

        if failed > 0:
            print("Failed Tests:")
            for result in self.test_results:
                if result["status"] == "FAILED":
                    print(f"   - [{result['id']}] {result['description']}")
                    print(f"     Reason: {result.get('reason', 'Unknown')}")

        # Save report to file
        report_path = self.project_root / "docs" / "test_report.json"
        report_path.parent.mkdir(parents=True, exist_ok=True)

        report_data = {
            "timestamp": datetime.now().isoformat(),
            "total": total,
            "passed": passed,
            "failed": failed,
            "success_rate": passed/total*100,
            "results": self.test_results
        }

        with open(report_path, 'w', encoding='utf-8') as f:
            json.dump(report_data, f, indent=2, ensure_ascii=False)

        print(f"\n💾 Detailed report saved: {report_path}")

        return failed == 0


def main():
    """Main entry point."""
    script_dir = Path(__file__).parent
    project_root = script_dir.parent

    tester = InstructionUpdateTester(project_root)
    tester.run_all_tests()
    success = tester.generate_report()

    print("\n" + "=" * 60)
    if success:
        print("✅ All tests passed!")
        return 0
    else:
        print("⚠️ Some tests failed. Please review the report.")
        return 1


if __name__ == "__main__":
    sys.exit(main())
