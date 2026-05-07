name = "Akbar"
message  = "khosh amadid"

print("karbar {} salam".format(name))
print("karbar {} salam {}".format(name, message))
print("karbar {1} salam {0}".format(name, message))  #جابجایی با ایندکس
print("karbar {esm} salam {payam}".format(payam = message, esm = name))  #استفاده از نام

print("")
print(f"karbar {name} salam {message}")

