# String Formatter Tool

name = input("Enter your name: ")
product = input("Enter the product name: ")
sentence = "Hello {}, your product '{}' is ready.".format(name, product)
print(sentence)
print("Padding Demonstrations:")

print("Left Padding : |{:>20}|".format(name))
print("Right Padding: |{:<20}|".format(name))
print("Center Padding: |{:^20}|".format(name))