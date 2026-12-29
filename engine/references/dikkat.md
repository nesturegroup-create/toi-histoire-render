# Dikkat

| What happens | What to do |
|---|---|
| pip cannot install | Try again once. If one package stays missing, tell the user in one line that this chat cannot reach the package store, and suggest a new chat with code execution and network access turned on |
| "C compiler nahi mila" | `setup` tries `ziglang` from pip. Run `setup` again; it says what is missing |
| Voice model does not download | Everything except the ready voice works. Ask for an MP3, or try `setup` again later |
| Word model does not download | `awaaz` measures the pauses instead. Check the printed times against the text and correct cuts by hand |
| `render` is slow or was cut off | Run the same command again, it continues. Never delete the `frames...` folder in between. Test with `photo` at small size, render only finished scenes |
| Memory error or a killed process | `--workers 1` |
| A frame shows an old version | after editing a shot use `--phir-se s3`; after changing a person or place delete the `frames1080` folder |
| "error in s7" | run `photo` for a time inside that shot to see the message |
| Person is cut or tiny | move the eye along the look line, or change `look` z; a head of size 2 needs `look` about 0.5 higher |
| Person hidden | something of the place stands in between: move the person or the eye, or `hide=lambda c,col: c[:,1]<-1` to switch off parts by position |
| Hand looks broken | keep hands within .42 m of the shoulder (x ±.2, z 1.03); set `z='top'` when in front of the body |
| Video too big to send | send the 1080p file and say so |
