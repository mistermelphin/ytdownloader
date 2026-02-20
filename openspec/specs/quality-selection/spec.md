## ADDED Requirements

### Requirement: Retrieve available quality options
The system SHALL retrieve all available video+audio format combinations from YouTube for the given video and present them as a numbered list.

#### Scenario: Video with multiple quality options
- **WHEN** system retrieves format information for a video that has multiple resolutions
- **THEN** system SHALL display a numbered list of available qualities, each showing: resolution (e.g., 1080p, 720p, 480p, 360p), estimated file size, and codec information

#### Scenario: Video with limited quality options
- **WHEN** system retrieves format information for a video that has only one available resolution
- **THEN** system SHALL display that single option and automatically select it without prompting

### Requirement: Display video metadata before quality selection
The system SHALL display basic video information before showing quality options.

#### Scenario: Video metadata displayed
- **WHEN** system successfully retrieves video information
- **THEN** system SHALL display the video title and duration before listing quality options

### Requirement: Interactive quality selection
The system SHALL prompt the user to select a quality option from the displayed list.

#### Scenario: User selects a valid option
- **WHEN** user enters a number corresponding to a listed quality option
- **THEN** system SHALL proceed to download with the selected quality

#### Scenario: User enters invalid selection
- **WHEN** user enters a number outside the range of listed options or a non-numeric value
- **THEN** system SHALL display an error and prompt again for a valid selection

#### Scenario: User cancels selection
- **WHEN** user presses Ctrl+C during quality selection
- **THEN** system SHALL exit gracefully with a cancellation message
