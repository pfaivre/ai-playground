# ocr-agent

This agent will take an image and extract the text from it.

## usage

First, copy the `.env.template` file to `.env` then provide the values for each variables in it.

Then create the virtual environment:
```shell
source ./local-setup.sh
```

Finally, run the progam:
```shell
python ./main.py
2025-08-17 22:16:31,155 - INFO - Q: "samples/gavroche-small-tinted-stained.png"
2025-08-17 22:16:48,695 - INFO - HTTP Request: POST https://api.mistral.ai/v1/chat/completions "HTTP/1.1 200 OK"

Comparison results:
Left: expected text <=== ===> Right: extracted text
Depuis 1823, tandis que la gargote de    | Depuis 1823, tandis que la gargote de    |
Montfermeil sombrait et s'engloutissait  | Montfermeil sombrait et s'engloutissait  |
peu à peu, non dans l'abîme d’une        | peu à peu, non dans l'abîme d’une        |
banqueroute, mais dans le cloaque des    | banqueroute, mais dans le cloaque des    |
petites dettes, les mariés ______        | petites dettes, les ______ maries        |
Thénardier avaient eu deux autres        | Thénardier avaient eu deux autres        |
enfants; mâles tous deux. Cela faisait   | enfants; mâles tous deux. Cela faisait   |
cinq; deux filles et trois garçons.      | cinq; deux filles et trois garçons.      |
C’était beaucoup. La Thénardier s’était  | C’était beaucoup. La Thénardier s’était  |
débarrassée des deux derniers, encore    | débarrassée des deux derniers, encore    |
en bas âge et tout petits, avec un       | en bas âge et tout petits, avec un       |
bonheur singulier.                       | bonheur singulier.                       |
```
