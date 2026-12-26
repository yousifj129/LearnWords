# LearnWords

## Using the App

LearnWords is a vocabulary-building app that helps you learn new words while reading books. Here's how to use it:

1. Run the app and enter a word you'd like to learn.
2. The app will fetch the word's definition, synonyms, antonyms, and examples from a public dictionary API.
3. Review the word's information and add it to your vocabulary list.
4. Take a quiz to test your knowledge of the words you've learned.
5. to inspect and delete words you don't need anymore, click on the `Inspect words` button, and then double click the word you want to delete. Also, you can clear all with one button.
![alt text](https://github.com/yousifj129/LearnWords/blob/main/imgs/mainWindow.png?raw=true)
![alt text](https://github.com/yousifj129/LearnWords/blob/77f15d767c18a4c029ca83619fd69620f40b11eb/imgs/QuizWindow.png)
## Under the Hood

LearnWords uses the DictionaryAPI to fetch word data. New words appear immediately. The app saves them to the selected JSON file (default `learned_words.json`) after ten additions or three seconds from the first addition, whichever comes first. Closing the window or switching files saves any remaining words. This file stores all the words you've learned, along with their definitions, synonyms, antonyms, and examples.

The app uses the following:
* PySide6 for GUI
* requests for making API calls to DictionaryAPI
* json for storing and loading word data

## Features

* Learn new words and their meanings
* Review word definitions, synonyms, antonyms, and examples
* Take a quiz to test your knowledge
* Save learned words to a JSON file for later access (todo: have multiple JSON files for different sets of vocab and prebuilt vocab to make it easier to learn topic specific words (like the SAT, IELTS and others))

## License

LearnWords is licensed under the MIT License. See LICENSE for details.
