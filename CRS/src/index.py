"""Simple command-line campus recruitment candidate tracker."""

candidates: list[dict[str, str]] = []


def add_candidate() -> None:
	name = input("Candidate name: ").strip()
	role = input("Job role: ").strip()
	email = input("Email: ").strip()
	if not name or not role or not email:
		print("All fields are required.")
		return
	candidates.append({"name": name, "role": role, "email": email})
	print("Candidate added.")


def list_candidates() -> None:
	if not candidates:
		print("No candidates registered.")
		return
	for number, candidate in enumerate(candidates, start=1):
		print(f"{number}. {candidate['name']} — {candidate['role']} ({candidate['email']})")


def search_candidate() -> None:
	query = input("Search by name: ").strip().lower()
	matches = [candidate for candidate in candidates if query in candidate["name"].lower()]
	if not matches:
		print("No matching candidates found.")
		return
	for candidate in matches:
		print(f"{candidate['name']} — {candidate['role']} ({candidate['email']})")


def main() -> None:
	while True:
		print("\nCampus Recruitment System")
		print("1. Add candidate")
		print("2. List candidates")
		print("3. Search candidates")
		print("4. Exit")
		choice = input("Choose an option: ").strip()
		if choice == "1":
			add_candidate()
		elif choice == "2":
			list_candidates()
		elif choice == "3":
			search_candidate()
		elif choice == "4":
			print("Goodbye!")
			break
		else:
			print("Invalid option. Try again.")
if __name__ == "__main__":
	main()
