import sys

files = sys.argv
if len(files) == 1:
    print("Add files !!")
afiles = files[1:]
flags = []
files = []
for k in afiles:
    if "-c" in k or "-cw" in k or "-f" in k or "-d" in k or "-wc" in k or "-w" in k:
        flags.append(k)
    else:
        files.append(k)
# -c/-w/-cw or -wc /-d/-f(f ke badh jo bhi charecter ke words dhundne hai )
print(files)
print(flags)
print(
    "file_name        charactes/words/distinct alphabets/words contain this alphabets"
)
for flag in flags:
    for file in files:
        try:
            with open(file, "r") as f:
                text = f.read()
                words = text.split()
                # print(f"{file} : {len(words)}")
                if "-c" == flag:
                    print(f"{file}          {len(text.replace(' ', ''))}-->>characters")
                elif "-w" == flag:
                    print(f"{file}           {len(words)}-->>words")
                elif "-d" == flag:
                    print(
                        f"{file}          {len(set(text.replace(' ', '')))}->>distinct alphabets "
                    )
                elif "-f" in flag:
                    chare = flag[2:]
                    count = 0
                    for cword in words:
                        if chare in cword:
                            count += 1
                    print(f"{file}           {count}-->>words have {chare} character ")
                elif ("-cw" or "-wc" in flag) or ("." in flag):
                    print(f"{file}          {len(text.replace(' ', ''))}-->>character")
                    print(f"{file}           {len(words)}-->>words")
        except Exception:
            print(f"{file}          file not found")
