def longest(data):
    words = data.split()
    longest = ""
    for word in words:
        if len(word) > len(longest):
            longest = word
    print(f"Longest word : {longest}")


data = "Python makes programming very intersting"
longest(data)