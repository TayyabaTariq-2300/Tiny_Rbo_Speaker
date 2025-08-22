import os

if __name__ == '__main__':
    print("Welcome to robo speaker:")
    while True:
        x = input("Enter what do you want me to speak?")
        if x == 'exit':
            break
        command = f'powershell -Command "Add-Type –AssemblyName System.Speech; ' \
                  f'(New-Object System.Speech.Synthesis.SpeechSynthesizer).Speak(\'{x}\')"'
        os.system(command)
