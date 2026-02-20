## ADDED Requirements

### Requirement: Download video in MP4 format
The system SHALL download the selected video quality and save it as an MP4 file in the current working directory.

#### Scenario: Successful download
- **WHEN** user has selected a quality option and download completes
- **THEN** system SHALL save the file as `<video-title>.mp4` in the current directory, sanitizing the title for filesystem safety (removing special characters)

#### Scenario: File with same name already exists
- **WHEN** an MP4 file with the same name already exists in the current directory
- **THEN** system SHALL append a numeric suffix (e.g., `video (1).mp4`) to avoid overwriting

### Requirement: Display download progress
The system SHALL display a progress bar during download showing: percentage complete, download speed, downloaded size / total size, and estimated time remaining.

#### Scenario: Download in progress
- **WHEN** video is being downloaded
- **THEN** system SHALL display a progress bar that updates in real-time with percentage, speed (MB/s), downloaded/total size, and ETA

#### Scenario: Download completes
- **WHEN** download finishes successfully
- **THEN** system SHALL display a completion message with the final file path and total file size

### Requirement: Merge audio and video streams
The system SHALL automatically merge separate audio and video streams into a single MP4 file when the selected quality requires it (high resolutions on YouTube are served as separate streams).

#### Scenario: Separate streams need merging
- **WHEN** the selected quality provides video and audio as separate streams
- **THEN** system SHALL use ffmpeg to merge them into a single MP4 file and remove temporary stream files

#### Scenario: ffmpeg is not installed
- **WHEN** the selected quality requires stream merging but ffmpeg is not found on the system
- **THEN** system SHALL display a clear error message explaining that ffmpeg is required and how to install it, and exit with non-zero code

### Requirement: Handle download interruption
The system SHALL handle interruptions gracefully.

#### Scenario: User cancels download with Ctrl+C
- **WHEN** user presses Ctrl+C during an active download
- **THEN** system SHALL stop the download, clean up any partial/temporary files, and exit with a cancellation message

#### Scenario: Network error during download
- **WHEN** a network error occurs during download
- **THEN** system SHALL display an error message with details and clean up any partial files
