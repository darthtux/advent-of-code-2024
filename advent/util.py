from datetime import datetime


# simple function to get input
def readInput():
    myInput = []
    with open("input.txt") as file:
        for line in file:
            myInput.append(line.strip("\n"))
    return myInput


# simple function to write output to file
def writeOutput(output: list[str]):
    with open("output.txt", "w") as oFile:
        oFile.writelines(line + "\n" for line in output)
    return True


# Reset Log, typically run once at the beginning of the program
def logReset():
    with open("log.txt", "w") as logFile:
        currentDateTime = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        logFile.write("Starting at: " + currentDateTime + "\n")
        logFile.write("################\n")
        logFile.write("\n")


# write a line to the log file
def logWrite(output):
    with open("log.txt", "a") as logFile:
        currentDateTime = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        logFile.write(currentDateTime + ": " + output + "\n")


def increasing(i, j):
    returnCode = False
    if int(j) > int(i):
        returnCode = True
    return returnCode


def decreasing(i, j):
    returnCode = False
    if int(j) < int(i):
        returnCode = True
    return returnCode
