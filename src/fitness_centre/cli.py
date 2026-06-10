"""CLI orchestration — wires the UI to the services.

This is the modern, structured replacement for the original top-level script.
Every menu path from the original program is preserved:

* Main menu  → Login / Create account / Exit
* Logged-in  → View members / Add member / View equipment / Add equipment
"""

from __future__ import annotations

from .config import Settings
from .database import Database
from .exceptions import FitnessCentreError
from .models import User
from .repositories import EquipmentRepository, MemberRepository, UserRepository
from .services import AuthService, EquipmentService, MemberService
from .ui import UI


class App:
    """Top-level application controller."""

    def __init__(self, settings: Settings | None = None) -> None:
        self.settings = settings or Settings.from_env()
        self.ui = UI(self.settings.centre_name)
        self.db = Database(self.settings)

    # -- lifecycle ------------------------------------------------------------

    def run(self) -> int:
        """Start the application loop. Returns a process exit code."""
        try:
            self.db.connect()
            self.db.init_schema()
        except FitnessCentreError as exc:
            self.ui.error(str(exc))
            return 1

        users = UserRepository(self.db)
        self.auth = AuthService(users)
        self.members = MemberService(MemberRepository(self.db))
        self.equipment = EquipmentService(EquipmentRepository(self.db))

        self.ui.banner()
        try:
            self._main_menu()
        except (KeyboardInterrupt, EOFError):
            self.ui.warning("\nInterrupted.")
        finally:
            self.ui.footer()
            self.db.close()
        return 0

    # -- menus ----------------------------------------------------------------

    def _main_menu(self) -> None:
        while True:
            self.ui.menu(
                "Main Menu",
                [
                    ("1", "Login"),
                    ("2", "Create a new account"),
                    ("3", "Exit"),
                ],
            )
            choice = self.ui.ask("Enter your choice", default="3").strip()

            if choice == "1":
                user = self._login()
                if user:
                    self._dashboard(user)
            elif choice == "2":
                self._register()
            elif choice == "3":
                self.ui.info("Visit again — thank you!")
                return
            else:
                self.ui.error("Invalid choice. Please pick 1, 2 or 3.")

    def _login(self) -> User | None:
        self.ui.heading("Login")
        username = self.ui.ask("User ID")
        password = self.ui.ask("Password", password=True)
        try:
            with self.ui.loading("Verifying credentials"):
                self.ui.pause()
                user = self.auth.login(username, password)
        except FitnessCentreError as exc:
            self.ui.error(str(exc))
            return None
        self.ui.success(f"Welcome back, {user.full_name}!")
        return user

    def _register(self) -> None:
        self.ui.heading("Create Account")
        username = self.ui.ask("Choose a user ID")
        password = self.ui.ask("Create a password", password=True)
        full_name = self.ui.ask("Your full name")
        try:
            with self.ui.loading("Creating account"):
                self.ui.pause()
                self.auth.register(username, password, full_name)
        except FitnessCentreError as exc:
            self.ui.error(str(exc))
            return
        self.ui.success("Account created. You can now log in.")

    def _dashboard(self, user: User) -> None:
        while True:
            self.ui.menu(
                f"{self.settings.centre_name} — Dashboard",
                [
                    ("1", "View members"),
                    ("2", "Add a member"),
                    ("3", "View equipment"),
                    ("4", "Add equipment"),
                    ("5", "Log out"),
                ],
            )
            choice = self.ui.ask("Enter your choice", default="5").strip()

            if choice == "1":
                self._view_members()
            elif choice == "2":
                self._add_member()
            elif choice == "3":
                self._view_equipment()
            elif choice == "4":
                self._add_equipment()
            elif choice == "5":
                self.ui.info(f"Logged out. Goodbye, {user.full_name}.")
                return
            else:
                self.ui.error("Invalid choice. Please pick 1–5.")

    # -- member actions -------------------------------------------------------

    def _view_members(self) -> None:
        self.ui.heading("Members")
        with self.ui.loading("Loading members"):
            members = self.members.list_members()
        if not members:
            self.ui.empty_state("No members yet. Add your first one!")
            return
        self.ui.table(
            f"Total members: {len(members)}",
            ["ID", "Name", "Address", "Joined", "Amount Paid"],
            [
                (m.id, m.name, m.address, m.joined_date, f"{m.amount_paid:.2f}")
                for m in members
            ],
        )

    def _add_member(self) -> None:
        self.ui.heading("Add Member")
        try:
            member = self.members.add_member(
                name=self.ui.ask("Member name"),
                address=self.ui.ask("Address"),
                joined_date=self.ui.ask("Joined date (YYYY-MM-DD)"),
                amount_paid=self.ui.ask("Amount paid"),
            )
        except FitnessCentreError as exc:
            self.ui.error(str(exc))
            return
        self.ui.success(f"Member '{member.name}' added (ID {member.id}).")

    # -- equipment actions ----------------------------------------------------

    def _view_equipment(self) -> None:
        self.ui.heading("Equipment")
        with self.ui.loading("Loading equipment"):
            items = self.equipment.list_equipment()
        if not items:
            self.ui.empty_state("No equipment recorded yet.")
            return
        self.ui.table(
            f"Total equipment: {len(items)}",
            ["ID", "Name", "Purchased", "Last Service", "Active Users"],
            [
                (
                    e.id,
                    e.name,
                    e.purchase_date,
                    e.last_service_date or "—",
                    e.active_users,
                )
                for e in items
            ],
        )

    def _add_equipment(self) -> None:
        self.ui.heading("Add Equipment")
        try:
            item = self.equipment.add_equipment(
                name=self.ui.ask("Equipment name"),
                purchase_date=self.ui.ask("Purchase date (YYYY-MM-DD)"),
                last_service_date=self.ui.ask(
                    "Last service date (optional)", default=""
                ),
                active_users=self.ui.ask("Active users"),
            )
        except FitnessCentreError as exc:
            self.ui.error(str(exc))
            return
        self.ui.success(f"Equipment '{item.name}' added (ID {item.id}).")


def main() -> int:
    """Console entry point."""
    return App().run()
