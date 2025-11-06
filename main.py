import click
from bs4 import BeautifulSoup

@click.command()
@click.option('--file')
def get_file(file: str):
    mhtml_file = open(file, "r")
    mheml_content = mhtml_file.read()
    mhtml_file.close()

    soup = BeautifulSoup(mheml_content, "html.parser")
#    html_content = soup.find('html').prettify()
#    print(f"html content is {html_content}")
    results = soup.find_all('pre', class_='3D"input"')
    i = 1
    for result in results:
        file_name = "input/input" + str(i) + ".txt"
        file = open(file_name, "w")
        file.write(str(result.text))
        file.close()
        i += 1
#        print(result.text)
    i = 1
    results = soup.find_all('pre', class_='3D"answer"')
    for result in results:
        file_name = "output/output" + str(i) + ".txt"
        file = open(file_name, "w")
        file.write(str(result.text))
        file.close()
        i += 1

if __name__ == '__main__':
    get_file()
