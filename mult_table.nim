import std/random
import std/strformat

proc printMultiplicationTable(size: int) =
  for i in 1..size:
    for j in 1..size:
      stdout.write fmt"{i*j:3} "
    stdout.write "\n"

proc main() =
  # Generate a random filename
  randomize()
  let filename = fmt"mult_table_{rand(10000)}.txt"
  
  # Redirect stdout to the file
  let f = open(filename, fmWrite)
  stdout = f
  
  # Print the table
  printMultiplicationTable(10)
  
  # Close the file
  f.close()
  
  echo "Multiplication table saved to ", filename

main()