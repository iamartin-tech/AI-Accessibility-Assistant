
# JARVIS Document Assistant
## Software Requirements Specification

**Author:** Ian Martin  
**Institution:** Lamar University  
**Project:** AI-Assisted Software Development Project

---

## 1. Introduction

The JARVIS Document Assistant is a Python-based console application
designed to improve document accessibility through voice commands,
keyboard input, and text-to-speech functionality.

The application allows users to manage and access text documents
without requiring a graphical user interface.

This project builds upon the existing JARVIS application through
AI-assisted software development, improved functionality, testing,
error handling, and technical documentation.

## 2. Functional Requirements

| ID | Requirement | Status |
|---|---|---|
| FR-01 | The system shall recognize the wake word "Jarvis." | Existing |
| FR-02 | The system shall process supported voice commands. | Existing |
| FR-03 | The system shall accept keyboard commands. | Existing |
| FR-04 | The system shall allow users to create and store text documents. | Existing |
| FR-05 | The system shall allow users to import UTF-8 plain-text files. | Existing |
| FR-06 | The system shall display a list of stored documents. | Existing |
| FR-07 | The system shall allow document selection by name or number. | Existing |
| FR-08 | The system shall display selected document contents. | Existing |
| FR-09 | The system shall read selected documents aloud. | Existing |
| FR-10 | The system shall request confirmation before deleting documents. | Existing |
| FR-11 | The system shall maintain persistent JSON document storage. | Existing |
| FR-12 | The system shall display accessibility status information. | Existing |
| FR-13 | The system shall provide a help menu. | Existing |
| FR-14 | The system shall support voice and keyboard shutdown commands. | Existing |
| FR-15 | The system shall allow users to search documents by name or content. | Planned |
| FR-16 | The system shall allow users to export documents as text files. | Planned |
| FR-17 | The system shall provide improved document storage recovery. | Planned |
| FR-18 | Graphical User Interface | The system shall provide a graphical desktop interface for document management. |
| FR-19 | Graphical Document Management | The system shall allow users to create, import, select, preview, search, export, and delete documents through the graphical interface. |
| FR-20 | Graphical Text-to-Speech | The system shall allow users to initiate document reading through the graphical interface. |
| FR-21 | Stop Reading | The system shall allow users to interrupt active text-to-speech playback. |
| FR-22 | Restart Reading | The system shall allow users to restart reading the selected document from the beginning. |
| FR-23 | Windows Executable | The system shall provide a packaged Windows executable that does not require a separate Python installation. |
| FR-24 | Graphical Status Feedback | The system shall provide visual feedback for document operations, reading status, and application errors. |
| FR-25 | Shared Document Storage | The graphical and console applications shall use the same document storage format and share stored documents when launched from the same project directory. |


## 3. Non-Functional Requirements

| ID | Category | Requirement |
|---|---|---|
| NFR-01 | Usability | The system shall provide a clearly organized command-line menu. |
| NFR-02 | Accessibility | The system shall support voice and keyboard interaction. |
| NFR-03 | Reliability | The system shall handle invalid input without unexpectedly terminating. |
| NFR-04 | Reliability | The system shall preserve successfully saved documents between sessions. |
| NFR-05 | Performance | Background voice and speech processing shall minimize interference with keyboard interaction. |
| NFR-06 | Maintainability | The source code shall use meaningful function and variable names. |
| NFR-07 | Maintainability | The source code shall include appropriate comments and organized functions. |
| NFR-08 | Compatibility | The application shall target Windows and support other operating systems where dependencies are available. |
| NFR-09 | Privacy | Document contents shall be stored locally rather than uploaded by the document storage component. |
| NFR-10 | Data Integrity | The system shall use temporary file replacement when saving document storage. |
| NFR-11 | Testability | Core application functions shall be testable using automated or manual testing. |
| NFR-12 | Documentation | The project shall provide installation, usage, requirements, and development documentation. |
| NFR-13 | Version Control | Development changes shall be maintained through meaningful GitHub commits. |
| NFR-14 | Error Handling | The system shall provide understandable feedback when an operation fails. |
| NFR-15 | Usability | The graphical interface shall provide clearly labeled buttons, readable text, and organized navigation. |
| NFR-16 | Responsiveness | Text-to-speech operations shall run separately from the graphical interface to maintain interface responsiveness. |
| NFR-17 | Compatibility | The packaged desktop executable shall support Windows environments. |
| NFR-18 | Distribution | The compiled Windows application shall be available through GitHub Releases. |
| NFR-19 | Maintainability | The graphical interface shall reuse existing document management and storage functions from the core Python application. |
| NFR-20 | Playback Control | The application shall prevent overlapping text-to-speech playback when reading is restarted. |


## 4. System Assumptions

- Python 3.10 or newer is recommended.
- Required Python dependencies are installed.
- Users have permission to read and write files in the application directory.
- A microphone is available when voice interaction is required.
- Speakers or headphones are available when audible output is required.
- An internet connection is available when using online speech recognition.
- Keyboard interaction is available as an alternative to voice input.
- Imported documents use UTF-8 plain-text formatting.
- The application is intended primarily for individual users.
- Users understand that locally stored documents are not encrypted.
- Users understand that spoken input is processed through Google's
  online speech recognition service.

  ### Additional Assumptions

- Users of the graphical application have access to a mouse
  and keyboard.
- Windows users may download the packaged executable instead
  of installing Python and its dependencies.
- Users have permission to create and modify files in the
  application directory.
- Users will operate only one instance of the application
  when accessing the same document storage file.

## Project Scope

### In Scope

- Keyboard-based console interaction
- Voice-activated console commands
- Graphical desktop interface
- Document creation and storage
- Plain-text document import
- Document listing and selection
- Document preview
- Case-insensitive document search
- Text-to-speech document reading
- Stop and restart reading controls in the graphical interface
- Document export
- Document deletion with confirmation
- Persistent JSON storage
- Automatic backup and recovery
- Input validation and error handling
- Automated and manual software testing
- Standalone Windows executable
- Application distribution through GitHub Releases
- AI-assisted software development and documentation

### Out of Scope

- Voice-activated commands within the graphical interface
- Cloud-based document storage
- User authentication and account management
- Multi-user document management
- PDF and Microsoft Word document processing
- Mobile application development
- Web-based application development
- Simultaneous access to shared document storage by multiple
  application instances


These features may be considered for future application versions.

## 6. System Constraints

- Online speech recognition requires internet connectivity.
- Speech recognition accuracy may be affected by background noise.
- Voice interaction depends on microphone availability.
- Text-to-speech functionality depends on available speech engines.
- Operating system compatibility depends on installed audio dependencies.
- Local document storage depends on available disk space and permissions.
- The current application stores documents as plain text within JSON.
- Development must remain within the available project schedule.

  ### Additional Constraints

- The packaged executable is intended for Windows.
- The executable is not digitally signed and may generate a Windows SmartScreen warning.
- Voice-activated commands are currently limited to the console application.
- Restarting text-to-speech begins reading the selected document from the beginning rather than resuming playback.
- The graphical and console applications should not modify the same document storage file simultaneously.

## 7. Acceptance Criteria

The application will be considered successful when:

- The application starts without unexpected errors.
- Keyboard commands function correctly.
- Voice commands function when required resources are available.
- Users can create, import, select, display, read, and delete documents.
- Successfully saved documents remain available after restarting.
- Invalid input is handled appropriately.
- Completed application enhancements are verified through testing.
- Installation and usage instructions are accurate.
- AI-assisted development interactions are documented.
- The GitHub repository contains the required source code, documentation, and development history.

  ### Graphical Application Acceptance Criteria

- The graphical application launches successfully.
- Users can create, import, select, preview, search, export, and delete documents.
- Users can initiate text-to-speech reading.
- Users can stop active text-to-speech playback.
- Users can restart reading a selected document.
- Restarting playback does not produce overlapping speech.
- The graphical interface remains responsive during reading.
- Stored documents remain available after restarting the application.
- The Windows executable launches without requiring a separate Python installation.
- The executable operates outside the original development directory.
- The original console application remains available.
- Application documentation identifies current limitations and future development opportunities.


## Future Enhancements

- Integration of voice-activated commands into the graphical desktop interface.
- Fully hands-free graphical application navigation.
- Pause and resume text-to-speech playback.
- Adjustable speech rate, volume, and voice selection.
- PDF and Microsoft Word document support.
- Offline speech recognition.
- Document categorization and tagging.
- Advanced document search and filtering.
- Cloud-based storage and synchronization.
- Additional automated graphical interface testing.
- Digitally signed Windows executable.
- Packaged applications for Linux and macOS.

These enhancements are outside the scope of the current submission.
