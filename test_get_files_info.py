from functions.get_files_info import get_files_info

def test():
  tests = [".", "pkg", "/bin", "../"]
  for test in tests:
    result = get_files_info("calculator", test)
    print("Result for " + ("current" if test == "." else f"'{test}'") + " directory:")
    if result.startswith("Error"):
      result = "\t" + result
    print(result)
    print()

if __name__ == "__main__":
  test()