from pprint import pprint

import requests


class OpenAI:
    def __init__(self, request_type, prompt, file_name):
        self.request_type = request_type
        self.prompt = prompt
        self.file_name = file_name
        self.api_endpoint = "https://api.openai.com/v1/completions"
        self.api_key = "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"

    def generate_code(self):
        promt = self.prompt
        request_type = self.request_type
        request_headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {self.api_key}"
        }
        if request_type == 'python':
            request_data = {
                "model": "text-davinci-003",
                "prompt": f"My environment is: Windows 10, PyCharm IDE, Python 3.11, Playwright 1.31.1. "
                          f"As a python expert, write modern, optimized, simplified, readable, reusable code with explanation"
                          f"that conforms to best practices: {promt}. "
                          f"Variables don't have to shadow names from outer scope.",
                "max_tokens": 4097,
                "temperature": 0.5
            }
        elif request_type == 'simple':
            request_data = {
                "model": "text-davinci-003",
                "prompt": f"{promt}",
                "max_tokens": 4097,
                "temperature": 0.5
            }
        response = requests.post(self.api_endpoint, headers=request_headers, json=request_data)

        if response.status_code == 200:
            response_text = response.json()["choices"][0]["text"]
            with open(self.file_name, "w") as file:
                file.write(response_text)
        else:
            pprint(
                f"Request failed with status code: {str(response.status_code)} \n"
                f"Response body is: {str(response.json())}"
            )


# ['simple' or 'python']
api = OpenAI(
    request_type='python',
    prompt=f"Is it possible to run Python Playwright tests in parrallel in docker containers, "
           f"by not using Moon or Selenoid, but using GitLab CI? "
           f"Advice what I have to do to setup this, show me full extended precise guide step by step, "
           f"with all settings data for Dockerfile and .gitlab-ci.yml and etc",
    file_name='promt_answer.py'
)
api.generate_code()
