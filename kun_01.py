def count_vowels_and_consonants(text: str) -> dict:
    unli=["a","e","i","u","o"]
    count_unli=0
    count_undosh=0

    for i in text.lower():
     if i.isalpha():
        if i in unli:
         count_unli+=1
        else:
         count_undosh+=1
    return {"unli":count_unli,"undosh":count_undosh}

text=input("Matn kiriting:")
print(count_vowels_and_consonants(text))