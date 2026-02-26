inputFile = open("urls", "r+")
tempFile = inputFile.readlines()
outputFile = ("bukuimport.org", "x")

with open ("bukuimport.org", "a") as f:

    for tempLine in tempFile:
        tempString = tempLine.split(" ", 1)
        title = tempString[1].split("\n")

        begString = "* [["
        midString = "]["
        endString = "]]"

        completeString = begString + tempString[0] + midString + title[0] + endString + "\n"

        f.write(completeString)
