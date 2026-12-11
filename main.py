from setuptools.config.setupcfg import apply_configuration

from logic import *

def main():
   application = QApplication([])
   window = Logic()
   window.show()
   application.exec()

# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    main()

# See PyCharm help at https://www.jetbrains.com/help/pycharm/
