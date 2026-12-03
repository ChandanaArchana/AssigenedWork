# Speech to Text Application

This is a multilingual speech-to-text web application that transcribes audio in real-time. The application utilizes an open-source speech-to-text service and provides a user-friendly interface for transcription management.

## Features

- Real-time transcription of multilingual speech.
- Store and retrieve transcription history.
- User-friendly web interface for audio input and transcription display.
- CRUD operations for managing transcription records.

## Project Structure

```
speech-to-text-app
├── app
│   ├── __init__.py
│   ├── main.py
│   ├── routes
│   │   └── transcription_routes.py
│   ├── services
│   │   └── transcription_service.py
│   ├── models
│   │   └── transcription_model.py
│   ├── database
│   │   ├── __init__.py
│   │   └── db_config.py
│   └── templates
│       └── index.html
├── requirements.txt
├── config.py
├── README.md
└── .gitignore
```

## Installation

1. Clone the repository:
   ```
   git clone <repository-url>
   cd speech-to-text-app
   ```

2. Create a virtual environment:
   ```
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

## Configuration

Before running the application, configure the necessary settings in `config.py`, including API keys and database connection strings.

## Usage

1. Start the application:
   ```
   python app/main.py
   ```

2. Open your web browser and navigate to `http://localhost:5000` to access the application.

## Contributing

Contributions are welcome! Please open an issue or submit a pull request for any improvements or bug fixes.

## License

This project is licensed under the MIT License. See the LICENSE file for details.