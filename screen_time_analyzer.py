import re


class ScreenTimeAnalyzer:
    """Store and analyse daily app usage."""

    def __init__(self):
        self.activities = []

    @staticmethod
    def valid_app_name(name):
        # Letters, numbers, spaces and hyphens are allowed.
        return re.fullmatch(r"[A-Za-z0-9 -]+", name.strip()) is not None

    def add_activity(self, app_name, minutes):
        app_name = app_name.strip()

        if not self.valid_app_name(app_name):
            print("Invalid app name. Use letters, numbers, spaces or hyphens.")
            return False

        if minutes < 0:
            print("Usage cannot be negative.")
            return False

        self.activities.append({"app": app_name, "minutes": minutes})
        print(f"Added {app_name}: {minutes} minutes")
        return True

    def total_screen_time(self):
        return sum(item["minutes"] for item in self.activities)

    def most_used_app(self):
        if not self.activities:
            return None
        return max(self.activities, key=lambda item: item["minutes"])

    def search_app(self, name):
        pattern = re.compile(rf"^{re.escape(name.strip())}$", re.IGNORECASE)
        return [item for item in self.activities if pattern.fullmatch(item["app"])]

    def show_report(self):
        if not self.activities:
            print("No screen-time data yet.")
            return

        print("\n--- Daily Screen-Time Report ---")
        for item in self.activities:
            hours, minutes = divmod(item["minutes"], 60)
            print(f"{item['app']:<18} {hours}h {minutes}m")

        total = self.total_screen_time()
        hours, minutes = divmod(total, 60)
        print("-" * 35)
        print(f"Total: {hours}h {minutes}m")

        top_app = self.most_used_app()
        print(f"Most used: {top_app['app']} ({top_app['minutes']} min)")

    def show_over_limit(self, limit=60):
        results = [item for item in self.activities if item["minutes"] > limit]
        if not results:
            print(f"No apps exceeded {limit} minutes.")
            return

        print(f"Apps used for more than {limit} minutes:")
        for item in results:
            print(f"- {item['app']}: {item['minutes']} min")


def main():
    analyzer = ScreenTimeAnalyzer()

    while True:
        print("\n===== SCREEN TIME ANALYZER =====")
        print("1. Add app usage")
        print("2. Show report")
        print("3. Search app")
        print("4. Show apps over 60 minutes")
        print("5. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            app = input("App name: ")
            if not analyzer.valid_app_name(app):
                print("Invalid app name.")
                continue

            try:
                minutes = int(input("Minutes used: "))
            except ValueError:
                print("Please enter a whole number.")
                continue

            analyzer.add_activity(app, minutes)

        elif choice == "2":
            analyzer.show_report()

        elif choice == "3":
            name = input("App to search: ")
            matches = analyzer.search_app(name)
            if matches:
                for item in matches:
                    print(f"{item['app']}: {item['minutes']} min")
            else:
                print("App not found.")

        elif choice == "4":
            analyzer.show_over_limit()

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
