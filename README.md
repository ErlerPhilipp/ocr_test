# OCR Test
A small interactive tool to test OCR (Optical Character Recognition) on handwritten German texts.

![OCR Test](data/screenshot.png)


## Setup

Tested on Windows 10/11 with CUDA 12.6. We recommend installing the dependencies with venv and Pip.

``` bash
# clone this repo
git clone git@github.com:cg-tuwien/lidarscout_training.git

# go into the cloned dir
cd lidarscout_training

1. Create the virtual environment with: `python -m venv .venv`
2. Activate the virtual environment in a terminal with a matching script in `.venv\Scripts\`
   1. Windows Powershell: [Enable script execution via PS with admin rights](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_execution_policies?view=powershell-7.5): `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser`. Then activate the virtual environment in a normal terminal with `.venv\Scripts\Activate.ps1`.
   2. Windows CMD: Run `.venv\Scripts\activate.bat`
   3. Linux: Run `.venv\Scripts\activate`
3. Install all necessary dependencies with: `pip install -r requirements.txt`
```

## Run the Tool

1. Change the target image in the code. You can use an URL or a local path.
2. Run the tool with `python main.py`. Make sure you have activated the virtual environment as described above.
3. Select a line of text with a rectangle.
4. Wait a few seconds.
5. See the recognized text in the window. It will also be copied to the clipboard (Windows only).


## Credits

Based on: https://huggingface.co/fhswf/TrOCR_german_handwritten
