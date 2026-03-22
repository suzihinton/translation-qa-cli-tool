import sys

def main():
	if len(sys.argv) != 3:
		print("Usage: python3 checker.py original.txt translated.txt")
		return

	original_file = sys.argv[1]
	translated_file = sys.argv[2]

	with open(original_file, "r", encoding="utf-8") as f:
		original_text = f.read()

	with open(translated_file, "r", encoding="utf-8") as f:
		translated_text = f.read()

	print("=== Translation QA Check ===")
	print()

	print(f"Original length: {len(original_text)} characters")
	print(f"Translated length: {len(translated_text)} characters")

if __name__ == "__main__":
	main()
