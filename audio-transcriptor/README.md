# audio-transcriptor

This agent will transcribe any spoken sound into a text.

## usage

First, copy the `.env.template` file to `.env` then provide the values for each variables in it.

Then create the virtual environment:
```shell
source ./local-setup.sh
```

Finally, run the progam:
```shell
python ./main.py
2025-08-17 22:43:47,137 - INFO - Q: "samples/French_Can_you_tell_me_more_about_this_place.mp3"
2025-08-17 22:43:47,653 - INFO - HTTP Request: POST https://api.mistral.ai/v1/audio/transcriptions "HTTP/1.1 200 OK"
2025-08-17 22:43:47,686 - INFO - A: "Pouvez-vous me parler davantage de cet endroit ?"
```
