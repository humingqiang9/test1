# Multiplication Table Procedure in Nim

proc printMultiplicationTable(size: int) =
  ## Prints a multiplication table of given size
  for i in 1..size:
    for j in 1..size:
      let product = i * j
      # Format number to have at least 4 characters width
      let productStr = $product
      let padding = 4 - productStr.len
      for k in 1..padding:
        stdout.write(" ")
      stdout.write(productStr)
    stdout.write("\n")

# Example usage
printMultiplicationTable(10)