import tiktoken

encoder = tiktoken.get_encoding("cl100k_base")

text = "من دارم هوش مصنوعی یاد میگیرم ."

tokens = encoder.encode(text)

print(f" تعداد توکن{len(tokens)}")
print(f" توکن ها{tokens}")

decoded_text = encoder.decode(tokens)
print(f"  :  متن باز سازی شده {decoded_text}")
