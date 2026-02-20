## ADDED Requirements

### Requirement: Validate YouTube URL format
The system SHALL accept standard YouTube video URLs and reject invalid or non-YouTube URLs. Supported formats:
- `https://www.youtube.com/watch?v=VIDEO_ID`
- `https://youtube.com/watch?v=VIDEO_ID`
- `https://youtu.be/VIDEO_ID`
- `https://www.youtube.com/embed/VIDEO_ID`
- `https://m.youtube.com/watch?v=VIDEO_ID`

The system SHALL extract the video ID from any supported URL format.

#### Scenario: Valid full YouTube URL
- **WHEN** user provides `https://www.youtube.com/watch?v=dQw4w9WgXcQ`
- **THEN** system accepts the URL and extracts video ID `dQw4w9WgXcQ`

#### Scenario: Valid short YouTube URL
- **WHEN** user provides `https://youtu.be/dQw4w9WgXcQ`
- **THEN** system accepts the URL and extracts video ID `dQw4w9WgXcQ`

#### Scenario: URL with extra parameters
- **WHEN** user provides `https://www.youtube.com/watch?v=dQw4w9WgXcQ&t=120&list=PLtest`
- **THEN** system accepts the URL and extracts video ID `dQw4w9WgXcQ`, ignoring extra parameters

#### Scenario: Invalid URL provided
- **WHEN** user provides `https://vimeo.com/123456` or any non-YouTube URL
- **THEN** system SHALL display an error message indicating the URL is not a valid YouTube link and exit with non-zero code

#### Scenario: Malformed URL provided
- **WHEN** user provides a string that is not a valid URL (e.g., `not-a-url`)
- **THEN** system SHALL display an error message indicating the input is not a valid URL and exit with non-zero code

### Requirement: Verify video availability on YouTube
The system SHALL check that the video exists and is accessible on YouTube before proceeding to quality selection.

#### Scenario: Video is available
- **WHEN** user provides a URL for a publicly available video
- **THEN** system SHALL confirm the video exists and display the video title

#### Scenario: Video is private
- **WHEN** user provides a URL for a private video
- **THEN** system SHALL display an error message indicating the video is private and exit with non-zero code

#### Scenario: Video does not exist
- **WHEN** user provides a URL with a non-existent video ID
- **THEN** system SHALL display an error message indicating the video was not found and exit with non-zero code

#### Scenario: Video is age-restricted
- **WHEN** user provides a URL for an age-restricted video
- **THEN** system SHALL display an error message indicating the video is age-restricted and cannot be downloaded, and exit with non-zero code

### Requirement: URL is required as CLI argument
The system SHALL require exactly one positional argument — the YouTube video URL.

#### Scenario: No URL provided
- **WHEN** user runs the command without any arguments
- **THEN** system SHALL display usage information and exit with non-zero code

#### Scenario: URL provided as argument
- **WHEN** user runs the command with a YouTube URL as the first argument
- **THEN** system SHALL proceed to validate the URL
