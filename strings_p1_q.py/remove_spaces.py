def remove_spaces(text):
    return text.strip()


out=remove_spaces("    hello world     ")
print(out)
print(out.count(" "))
