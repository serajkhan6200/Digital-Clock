# Digital Clock ⏰

A simple and clean **Digital Clock** built using **Python and Tkinter**.

The application displays the current time in **12-hour format with AM/PM**, along with the current day, date, and author name.

## Features

* Displays current time
* 12-hour time format
* AM/PM display
* Displays current day
* Displays date in Day/Month/Year format
* Automatically updates every second
* Simple and clean user interface
* Displays author name

## Technologies Used

* Python
* Tkinter
* Time Module

## How to Run

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Open the Project Folder
cd Digital-Clock

### Step 3: Run the Application
python app.py

## Display
The clock displays information like:

09:45:30 PM
Wednesday
12/08/2026
Created by Mohammad Serajuddin


## How It Works
The project uses Python's built-in `time` module to get the current time and date.

### Time Format
python
time.strftime("%I:%M:%S %p")

* `%I` → Hour in 12-hour format
* `%M` → Minutes
* `%S` → Seconds
* `%p` → AM/PM

### Date Format
python
time.strftime("%d/%m/%Y")

* `%d` → Day
* `%m` → Month
* `%Y` → Year

The Tkinter `after()` method is used to update the clock every second.

## Author
**Mohammad Serajuddin**

Built using **Python and Tkinter**.

## License
This project is created for learning and educational purposes.
