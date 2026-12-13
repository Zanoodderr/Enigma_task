
import sys

alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def getLetterIndex(letter, rotor):
    i = 0
    for a in rotor:
        if a == letter:
            return i
        i += 1


def getMatchingLetter(rotor1, rotor2, letter):
    index = getLetterIndex(letter, rotor1)
    return rotor2[index]


def shiftAlphabet(shift):
    shift = shift % 26
    return alphabet[shift:] + alphabet[:shift]


def startingShift(message, shiftNumber, decode=False):
    result = ""

    for i in range(len(message)):
        shift = shiftNumber + i

        if decode:
            shift = -shift

        shiftedAlphabet = shiftAlphabet(shift)
        result += getMatchingLetter(
            alphabet, shiftedAlphabet, message[i]
        )

    return result


def applyRotor(message, rotor1, rotor2):
    result = ""

    for letter in message:
        result += getMatchingLetter(rotor1, rotor2, letter)

    return result


operation = input()
pseudo_random_number = int(input())
rotors = list()

for i in range(3):
    rotors.append(input())

message = input()

if operation == "ENCODE":
    message = startingShift(message, pseudo_random_number)

    for rotor in rotors:
        message = applyRotor(message, alphabet, rotor)

elif operation == "DECODE":
    for rotor in reversed(rotors):
        message = applyRotor(message, rotor, alphabet)

    message = startingShift(message, pseudo_random_number, True)

print(message)
