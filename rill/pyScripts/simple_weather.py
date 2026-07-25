# py -m pip install requests:
import requests


# Robin Karp's algorithm:
def rabin_karp_search(text, pattern):
    pattern_hash = hash(pattern)
    window_hash = hash(text[:len(pattern)])

    for i in range(len(text) - len(pattern) + 1):
        if pattern_hash == window_hash and text[i:i + len(pattern)] == pattern:
            # print(True)
            return i
        window_hash = hash(text[i + 1:i + len(pattern) + 1])
    # print(False)
    return None


# I found this in the HTML code (https://yandex.ru/pogoda)
tempareture_tag = "AppFactTemperature_value"
sign_tag = "AppFactTemperature_sign__1MeN4 AppFactTemperature_attr__8pcxc"

while True:
    location = input("location: ").lower()
    if location == "exit" or location == "quit":
        break

    # get the page markup
    request = requests.get(f"https://yandex.ru/pogoda/ru/{location}")

    # quick fix:
    # data = request.text

    # cut off the excess
    data = request.text[75000:76000:1]
    del request

    # Get the index where the pattern match was found:
    temperature_index = rabin_karp_search(data, tempareture_tag)
    sign_index = rabin_karp_search(data, sign_tag)

    # print(temperature_idx, sign_idx)

    if temperature_index:
        # search for temperature value
        # for a two-digit number:
        temperature = data[temperature_index+33:temperature_index+35:1]
        # for a single digit number:
        if not temperature[-1].isdigit():
            temperature = data[temperature_index+33:temperature_index+34:1]

        # get the sign before the temperature (+/- or if zero then nothing):
        if sign_index:
            if temperature != '0':
                sign = data[sign_index+63:sign_index+64:1]
            else:
                sign = ''
        else:
            raise Exception

        # output:
        print(f"It's {sign}{temperature}° in {location.capitalize()} now")

    else:
        print("Location not found :(")
