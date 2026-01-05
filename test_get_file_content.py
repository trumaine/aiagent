from functions.get_file_content import get_file_content

def test():
    result = get_file_content("calculator", "lorem.txt")
    print("Result for 'lorem.txt':")
    print("\tLength: ", len(result))
    print("\tLast Line: ", result.strip().splitlines()[-1])
    print()

    cases = [
       "main.py", 
       "pkg/calculator.py", 
       "/bin/cat", 
       "pkg/does_not_exist.py"
       ]
    for case in cases:
      result = get_file_content("calculator", case)
      print(f"Result for '{case}':")
      if result.startswith("Error"):
        result = "\t" + result
      print(result)
      print()


if __name__ == "__main__":
  test()