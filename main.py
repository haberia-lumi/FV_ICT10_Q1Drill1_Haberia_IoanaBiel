from pyscript import display, document

#string variables
passed = "Passed"
failed = "Failed"

#getting inputed values
def adding_numbers(e):  
  grade1 = float(document.getElementById("score1").value)
  grade2 = float(document.getElementById("score2").value)
  
  #setting limit 
  if grade1 > 100 or grade2 > 100:
    display("❌ Error: Grades must not be greater than 100", target="result")

  #formula
  else:
    added = grade1 + grade2
    average = added / 2

    #display pass or fail
    if average >= 75:
      display(passed, target="result")
    else:
      display(failed, target="result")

    #display computed average
    display(average, target="result")

