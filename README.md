
# JARVIS Document Assistant

## Quick Start - Windows Desktop Application

The JARVIS Document Assistant is available as a standalone Windows
desktop application. A separate Python installation is not required
when using the packaged executable.

### Download

[Download JARVIS v2.0.0 for Windows](https://github.com/iamartin-tech/AI-Accessibility-Assistant/releases/tag/v2.0.0)

### Launch Instructions

1. Open the release page using the download link above.
2. Download `JARVIS.exe` from the Assets section.
3. Create a dedicated folder named `JARVIS`.
4. Move the downloaded executable into the folder.
5. Double-click `JARVIS.exe` to launch the application.

The application automatically creates its local document storage
file when documents are saved.

### Available Application Versions

| Version | Interface | Input Methods |
|---|---|---|
| Windows Desktop Executable | Graphical | Mouse and keyboard |
| Python Desktop Application | Graphical | Mouse and keyboard |
| Original Console Application | Console | Keyboard and voice commands |

Voice-activated commands remain available in the original console
application. Integration of voice-activated commands into the
graphical desktop interface is planned for future development.

### Desktop Application Preview

![JARVIS Desktop Application](screenshots/GUI_Dashboard.png)


## Project Overview

JARVIS is a Python-based, voice- and keyboard-accessible document management application. It allows users to store, import, organize, search, display, read aloud, export, and delete text documents through a console interface.

The project demonstrates the use of artificial intelligence throughout requirements analysis, software design, implementation, debugging, testing, and documentation.

## Features

- Voice commands using the wake word **Jarvis**.
- Keyboard commands as an alternative to voice input.
- Text-to-speech document reading and spoken feedback.
- Manual document entry and UTF-8 text file import.
- Document listing, selection, display, and deletion.
- Case-insensitive search by document name or content.
- Plain-text document export with overwrite confirmation.
- Persistent local JSON document storage.
- Automatic backup recovery and preservation of damaged storage files before replacement.
- Input validation, error handling, and accessibility status reporting.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.12.10 | Recommended development and execution environment |
| SpeechRecognition 3.14.3 | Speech recognition through Google's recognition service |
| PyAudio 0.2.14 | Microphone audio input |
| pyttsx3 2.99 | Fallback text-to-speech engine |
| Native operating system speech | Windows System.Speech, macOS say, or Linux eSpeak when available |
| JSON | Persistent document storage |
| unittest | Automated software testing |
| Eclipse / PyDev | Development environment |
| GitHub | Version control and project documentation |
| ChatGPT | AI-assisted software development |

## Installation and Setup

### Prerequisites

- Python 3.12 (Python 3.12.10 was used for development).
- Git, or the ability to download and extract a ZIP file from GitHub.
- Internet access for dependency installation and voice recognition.
- A microphone for voice input (optional for keyboard operation).
- Speakers or headphones for spoken output.

Python 3.12 is recommended because PyAudio installation encountered a PortAudio build error under Python 3.14 on Windows.

### Windows — Command Prompt

**1. Download the project.**

```cmd
git clone https://github.com/iamartin-tech/AI-Accessibility-Assistant.git
cd AI-Accessibility-Assistant
```

Alternatively, select **Code > Download ZIP** on GitHub, extract the ZIP, and open Command Prompt in the extracted project folder. If you already have the project, skip the download step.

**2. Create a virtual environment.**

```cmd
py -3.12 -m venv venv
```

**3. Activate the virtual environment.**

```cmd
venv\Scripts\activate
```

**4. Verify Python and install dependencies.**

```cmd
python --version
python -m pip install -r requirements.txt
```

**5. Start JARVIS.**

```cmd
python aiproject.py
```

Wait for the startup message, **Jarvis is online**, and the main menu. Type a menu number and press Enter, or use a voice command.

For subsequent sessions, open Command Prompt in the project folder, activate the existing virtual environment, and run `python aiproject.py`. You do not need to reinstall dependencies each time.

### Linux / macOS

```bash
git clone https://github.com/iamartin-tech/AI-Accessibility-Assistant.git
cd AI-Accessibility-Assistant
python3.12 -m venv venv
source venv/bin/activate
python -m pip install -r requirements.txt
python aiproject.py
```

On Ubuntu/Debian, PortAudio development libraries and eSpeak may be needed:

```bash
sudo apt install portaudio19-dev python3-dev espeak-ng
```

On macOS, installing PortAudio with Homebrew (`brew install portaudio`) may be necessary. Python 3.12 must already be installed. Platform-specific setup may vary; the final Windows development environment is the primary reference.

## Application Usage

| Keyboard | Voice command | Function |
|---|---|---|
| 1 | Jarvis store document | Enter and save a new document |
| 2 | Jarvis import file | Import a UTF-8 text file |
| 3 | Jarvis list documents | List saved documents |
| 4 | Jarvis select document | Select a document by name or number |
| 5 | Jarvis show document | Display the selected document |
| 6 | Jarvis read | Read the selected document aloud |
| 7 | Jarvis delete document | Delete a document after confirmation |
| 8 | Jarvis status | Display accessibility status |
| 9 | Jarvis help | Display the command menu |
| 10 | Jarvis search documents | Search document names and contents |
| 11 | Jarvis export document | Export the selected document |
| 0 | Jarvis exit | Close the application |

When JARVIS asks a follow-up question, type the response and press Enter or speak the response directly. The wake word is not required for follow-up answers.

### Store a Document

1. Enter `1` or say `Jarvis store document`.
2. Provide a document name.
3. Enter or dictate the document content.
4. Type `END` on a separate line or say `FINISHED` to save it.

### Import a Document

1. Enter `2` or say `Jarvis import file`.
2. Enter the path to a UTF-8 text file, such as `sampledoc.txt` from the project directory.
3. Provide a document name or press Enter to use the suggested filename without its extension.
4. Confirm replacement if a document with that name already exists.

Empty and whitespace-only files are rejected.

### Select, Display, and Read a Document

Enter `3` to list documents, then `4` to select one by name or number. Enter `5` to display its contents or `6` to read it aloud. If no document is selected, JARVIS prompts for a selection.

### Search Documents

1. Enter `10` or say `Jarvis search documents`.
2. Provide a word or phrase, such as `sample`.
3. Review the displayed and spoken matching document names.
4. Use option `4` to select a matching document if desired.

Search is case-insensitive and supports partial matches in document names and contents. It does not modify stored documents or change the selected document.

### Export a Document

1. Select an existing document using option `4`.
2. Enter `11` or say `Jarvis export document`.
3. Enter a destination filename, such as `exported_document.txt`, or a complete path to a file in an existing directory.
4. If the file already exists, enter `yes` to replace it or `no` to cancel.
5. Open the exported file in a text editor to view its contents.

The `.txt` extension is added automatically if no extension is supplied. Other extensions are rejected. Relative paths are resolved from the current working directory.

### Delete a Document and Exit

Enter `7`, select the document to delete, and confirm with `yes`. Enter `0` or say `Jarvis exit` to close the application.

## Document Storage and Recovery

JARVIS stores documents locally in `documents.json` beside `aiproject.py`. The file is created automatically when documents are saved.

```json
{
    "Sample Document": "This is an example document.",
    "Project Notes": "Notes about the JARVIS project."
}
```

| File | Purpose |
|---|---|
| `documents.json` | Current document collection |
| `documents.json.tmp` | Temporary file used during saving |
| `documents.json.bak` | Previous valid storage version |
| `documents.json.bak.tmp` | Temporary backup file |
| `documents.json.corrupt-*` | Preserved damaged storage files |

When saving, the application writes a temporary file before replacing the primary storage file. A previous valid version is retained as a backup. If the primary file is missing or invalid, JARVIS attempts to load the backup. If neither can be loaded, the application starts with an empty collection. Invalid JSON in the primary file is preserved before a successful subsequent replacement.

Recovery is limited to the previous valid backup and may not include the most recent changes. Do not deliberately corrupt your real document storage to test recovery.

## Software Design

The application separates command interpretation, document operations, storage, and speech processing into functions. Keyboard input, microphone input, and speech output use background threads and queues, while the main thread dispatches commands.

```mermaid
flowchart TD
    A[Keyboard input] --> C[Command queue]
    B[Voice input] --> C
    C --> D[Command interpreter]
    D --> E[Document operations]
    E --> F[JSON storage and backup]
    E --> G[Text file import and export]
    E --> H[Console output]
    E --> I[Text-to-speech queue]
    I --> J[Speech output]
```

## Project Structure

```text
AI-Accessibility-Assistant/
|-- aiproject.py
|-- requirements.txt
|-- requirements.md
|-- README.md
|-- .gitignore
|-- sampledoc.txt
|-- Docs/
|-- screenshots/
`-- tests/
    |-- __init__.py
    |-- test_commands.py
    |-- test_documents.py
    |-- test_search.py
    `-- test_export.py
```

The `Docs` folder contains project documentation, including the planning document, installation guide, and AI usage log. The `screenshots` folder contains application and testing evidence. Local environments and private storage files should not be committed.

## Testing

Activate the virtual environment before running tests from the project directory.

```cmd
python -m unittest discover -s tests -v
```

Individual test modules can also be executed:

```cmd
python -m unittest tests.test_commands -v
python -m unittest tests.test_documents -v
python -m unittest tests.test_search -v
python -m unittest tests.test_export -v
```

| Test module | Planned test count | Coverage |
|---|---:|---|
| test_commands.py | 14 | Keyboard and voice command interpretation |
| test_documents.py | 14 | Document lookup, file reading, JSON persistence and invalid storage |
| test_search.py | 11 | Search matching, empty input and command interpretation |
| test_export.py | 9 | File creation, UTF-8, overwrite protection, invalid paths and cancellation |
| **Total** | **48** | **Automated tests across the four modules** |

The automated tests use temporary files and mocked speech where appropriate. Run the complete suite to obtain the actual pass/fail results. Microphone and speech output require manual testing.

### Manual Testing

| Test | Expected result |
|---|---|
| Start application | Startup message and menu appear |
| Store and import documents | Documents are saved and selected |
| Import empty file | File is rejected |
| List and select documents | Correct names and selection are displayed |
| Display and read document | Content is displayed and read aloud |
| Search by name or content | Matching documents are returned regardless of case |
| Search with no matches or blank input | Appropriate feedback is provided |
| Export document | UTF-8 text file contains the selected content |
| Decline overwrite | Existing exported file is unchanged |
| Delete document | Document is removed after confirmation |
| Restart application | Saved documents remain available |
| Recovery using isolated test storage | Previous valid backup loads when primary storage is invalid |
| Accessibility status and voice commands | Available input methods are reported and voice commands work when configured |
| Exit | Application closes |

## Screenshots

### Application Startup

![Application Startup](screenshots/Application%20Startup.png)

### Document Selection

![Document Selection](screenshots/Document%20Selection.png)

### Document Display, Accessibility Status, and Exit

![Document Display and Accessibility Status](screenshots/Document%20Show_Accessibility%20Status_App%20Close.png)

Additional screenshots of the search, export, input validation, and automated testing are located in the [screenshots folder](screenshots/).

## AI-Assisted Development

ChatGPT was used to assist with project planning, requirements refinement, implementation suggestions, debugging, test development, and documentation. The development process included reviewing generated code, integrating changes into the existing application, and executing tests in the local development environment.

The project planning document and AI usage log in [Docs](Docs/) provide additional information about the development process. Functional and nonfunctional requirements are documented in [requirements.md](requirements.md).

## Troubleshooting

| Problem | Recommended action |
|---|---|
| Python command not recognized | Install Python 3.12 and verify the Windows Python launcher with `py -0p`. |
| Virtual environment not found | Create it using `py -3.12 -m venv venv` from the project directory. |
| PyAudio installation fails | Verify that the virtual environment uses Python 3.12 rather than Python 3.14. |
| Missing Python modules | Activate the virtual environment and rerun `python -m pip install -r requirements.txt`. |
| Microphone unavailable | Check microphone permissions and audio settings, or use keyboard commands. |
| Speech recognition unavailable | Check internet access or use keyboard commands. |
| No spoken output | Check system audio and the operating system speech engine. |
| File import fails | Verify the path, permissions, and UTF-8 encoding. |
| Export fails | Verify the destination directory exists and is writable. |
| Storage warning appears | Preserve the storage and backup files before attempting manual recovery. |

## Privacy and Limitations

Documents are stored locally in unencrypted JSON files. Voice recognition uses Google's online recognition service, so spoken audio may be transmitted to that service. Keyboard input does not require online speech recognition. Avoid storing or dictating sensitive information without appropriate safeguards.

The current version uses a console interface and supports plain-text document import and export. Voice recognition depends on microphone quality, internet access, and service availability. The application is intended for single-user local operation.

## Future Enhancements

- Graphical desktop interface.
- Offline speech recognition.
- PDF and Word document support.
- Document editing and categorization.
- Additional accessibility settings.
- Multiple backup versions and enhanced data protection.

## Author

Ian Martin  
Lamar University  
COSC 4272 — Senior Assessment

- [GitHub Repository](https://github.com/iamartin-tech/AI-Accessibility-Assistant)
- [Professional Portfolio](https://iamartin-tech.github.io/github-portfolio/)
