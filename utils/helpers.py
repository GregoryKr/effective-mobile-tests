import os
import json
from datetime import datetime


class TestReporter:
    """Класс для генерации отчетов о тестировании"""

    @staticmethod
    def generate_json_report(test_results, filename="reports/test_report.json"):
        """Генерация JSON отчета"""
        os.makedirs(os.path.dirname(filename), exist_ok=True)

        report_data = {
            "timestamp": datetime.now().isoformat(),
            "total_tests": len(test_results),
            "passed": sum(1 for r in test_results if r["status"] == "passed"),
            "failed": sum(1 for r in test_results if r["status"] == "failed"),
            "results": test_results
        }

        with open(filename, "w", encoding="utf-8") as f:
            json.dump(report_data, f, indent=2, ensure_ascii=False)

        return report_data

    @staticmethod
    def print_test_summary(test_results):
        """Печать сводки по тестам"""
        print("\n" + "=" * 60)
        print("СВОДКА ПО ТЕСТАМ")
        print("=" * 60)

        passed = sum(1 for r in test_results if r["status"] == "passed")
        failed = sum(1 for r in test_results if r["status"] == "failed")
        total = len(test_results)

        print(f"Всего тестов: {total}")
        print(f"Пройдено: {passed} ({passed / total * 100:.1f}%)")
        print(f"Провалено: {failed} ({failed / total * 100:.1f}%)")
        print("=" * 60)

        if failed > 0:
            print("\nПроваленные тесты:")
            for result in test_results:
                if result["status"] == "failed":
                    print(f"  - {result['name']}: {result.get('error', 'Неизвестная ошибка')}")


def wait_for_element(page, selector, timeout=10000):
    """Ожидание элемента с таймаутом"""
    try:
        page.wait_for_selector(selector, timeout=timeout)
        return True
    except:
        return False


def highlight_element(page, selector, color="red", duration=1000):
    """Подсветка элемента на странице (для отладки)"""
    page.evaluate(f"""
        element = document.querySelector('{selector}');
        if (element) {{
            original_style = element.style.outline;
            element.style.outline = '2px solid {color}';
            setTimeout(() => {{
                element.style.outline = original_style;
            }}, {duration});
        }}
    """)