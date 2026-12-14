import logging

url = "https://www.duckduckgo.com"


logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        filename="app_new.log",
        filemode="w"
)
