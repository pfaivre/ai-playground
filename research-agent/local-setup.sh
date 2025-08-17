#!/usr/bin/bash

print_command() {
    RESET="\x1B[0m"
    CLREOL="\x1B[K" # Needed to continue background color to the end of the line
    bg_black="\x1b[48;2;0;0;0m"
    fg_turqoise="\x1b[38;5;121m"
    echo -e "$bg_black$fg_turqoise$1$CLREOL$RESET"
}

create_venv() {
    print_command "python -m venv .venv"
    python -m venv .venv
}

activate() {
    print_command ".venv/bin/activate"
    . .venv/bin/activate
}

upgrade_pip() {
    print_command "python -m pip install pip --quiet --upgrade"
    python -m pip install pip --quiet --upgrade
}

install_requirements() {
    print_command "pip install --quiet -r requirements.txt"
    pip install --quiet -r requirements.txt
}

#####################
# Start of the script

create_venv
activate
upgrade_pip
install_requirements
