from functions.write_file import write_file

def test():
  tests = [
    ["lorem.txt", "wait, this isn't lorem ipsum"],
    ["pkg/morelorem.txt", "lorem ipsum dolor sit amet"],
    ["/tmp/temp.txt", "this should not be allowed"],
  ]
  for test in tests:
    result = write_file('calculator', test[0], test[1])
    if result.startswith("Error"):
      result = "\t" + result
    print(result)
    print()

if __name__ == "__main__":
  test()