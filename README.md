# data_structures_final_project
# Introduction/Overview
- My final project is a Filmmaking Brainstorming Tool that has two elements: the first is a tool that prompts the user for a theme and generates a list of related themes and traits, visual motifs, and colors that could be used to convey that theme to the audience during filmmaking. The second is a casting tool that generates a list of the best-fitting actors for the theme that the user has inputted.
- The main function is cli.py, which is where the command line interface is written.
    - actor_profiles.json and theme_motifs.json are the data sources that the program uses to run
    - models.py contains the classes that read in data and convert it into a usable format for the program
    - casting_engine.py is where the majority of the program is, as that function combines the Actor and Theme classes from models.py with the MaxHeap to accomplish most of the program's functions
    - max_heap.py is my code for the MaxHeap I implemented as part of the Bootstrap project. The other part of the Bootstrap project, where I compare my MaxHeap to the built-in python heapq, is found in benchmark_heap.py
    - unit tests for all of the program's classes and functions are found in the files beginning with test, and those filenames correspond to the classes/functions tested in that file
      
# Key Points
- Construction of different Python classes with constructor and class methods
    - using classes to build up different classes/use of import statements
- Efficient uses of data structures based on program needs
    - writing .json files as dictionaries versus lists based on program structure
    - prioritizing O(1) lookup times for themes by using hash table/dictionary structure
- Effective use of Max Heap to organize and fetch data according to program needs
    - implementation of insert/remove and percolate up/down according to specific Python classes
    in this program
- Organizing and cleaning data to make an intuitive user interface
- writing unittests to cover edge cases


# Lessons Learned
- need for clean file organization and separation of classes: I had an issue where I accidentally created a circular import statement by putting my Actor and Theme classes into Casting Engine, and then writing Max Heap so that Casting Engine had to be imported before it was initialized. I fixed it by putting Actor and Theme into a separate file
- I learned how to use the unittest library, including when best to use functions like assertAlmostEqual (for floats) versus assertEqual (for other values) 
- Learned how to effectively get user input using loops from the command line: I had an issue originally figuring out how to best implement the cli for users, and I had some issues with my loop logic where I wasn't checking the error cases in the correct order, causing the loop to break or run forever. I had to move lines around until I eventually found the best order.

# Use of AI
- I used AI a fair amount over the course of this project. It helped me draft the original plan for the project and gave me realistic guidance on what elements I could feasibly include.
- In terms of coding, I used the AI to generate the actor_profiles and theme_motifs data sets, and also asked it for outlines for the rest of my code so that I knew where to start but could implement the logic by myself. I also used it to double check that my unit testing covered all edge cases, and had it generate the format for the CLI.

# Other Notes
- review get top K actors functions and max_heap/heapq comparison times
- review implementation of themes hash table
