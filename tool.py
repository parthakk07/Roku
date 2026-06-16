import sys

files = sys.argv
if len(files) == 1:
    print("Add files !!")

afiles = files[1:]
flag = []
files = []

if "-cw" in afiles or "-wc" in afiles:
    if "-c" in afiles:
        afiles.remove("-c")
    if "-w" in afiles:
        afiles.remove("-w")

if "-cw" in afiles and "-wc" in afiles:
    afiles.remove("-cw")

if "-cwd" in afiles:
    if "-c" in afiles:
        afiles.remove("-c")
    if "-w" in afiles:
        afiles.remove("-w")
    if "-d" in afiles:
        afiles.remove("-d")

for k in afiles:
    if (
        k == "-c"
        or k == "-w"
        or k == "-d"
        or k == "-cw"
        or k == "-wc"
        or k == "-cwd"
        or k.startswith("-f=")
    ):
        flag.append(k)
    else:
        files.append(k)
# -c/-w/-cw or -wc /-d/-f(f ke badh jo bhi charecter ke words dhundne hai )
print(f"{'File Name'.ljust(20)}{'Result'}")
for file in files:
    msg = []
    try:
        with open(file, "r") as f:
            text = f.read()
            words = text.split()
            if "-c" in flag or "-cwd" in flag:
                Characters = len(text.replace(" ", ""))
                msg.append(f"{Characters} Characters")

            if "-w" in flag or "-cwd" in flag:
                Words = len(words)
                msg.append(f"{Words} Words")
            if "-d" in flag or "-cwd" in flag:
                Distinct_Alphabet = len(set(text.replace(" ", "")))
                msg.append(f"{Distinct_Alphabet} Distinct Alphabet")
            for fk in flag:
                if fk.startswith("-f="):
                    chare = fk.split("=")[1]
                    chare = chare.replace("<", "")
                    chare = chare.replace(">", "")
                    count_alpha = 0
                    for cword in words:
                        if chare in cword:
                            count_alpha += 1
                    msg.append(f"{count_alpha} Words have this alphabet '{chare}'")
            if "-cw" in flag or "-wc" in flag:
                msg.append(
                    f"{len(words)} Words , {len(text.replace(' ', ''))} Characters"
                )
        result = " , ".join(msg)
        print(f"{file.ljust(20)}{result}")
    except Exception:
        print(f"{file.ljust(20)}'File Not Found !!'")
