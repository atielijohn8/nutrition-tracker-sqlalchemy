#!/usr/bin/env python3

from models import init_db
from lib import MainMenu

def main():
    # Initialize database
    init_db()
    
    # Start CLI application
    menu = MainMenu()
    menu.run()

if __name__ == "__main__":
    main()