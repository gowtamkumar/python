import tiktoken

enc = tiktoken.encoding_for_model("gpt-4")

text = "Hey my name is gowtam kumar"

token = enc.encode(text)
# [19182, 856, 836, 374, 342, 363, 73807, 597, 31967]
print("encode", token)


decode = enc.decode([19182, 856, 836, 374, 342, 363, 73807, 597, 31967])
print("Decode", decode)
