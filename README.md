# give-code-face

**Seyram Nyakpo** 

**Cohort C**

**Brief chosen:** Grade checker

## How to run main.py
Open it in the python app / any software that can read python code to run the back-end code or copy-paste the link below into a browser to use the front-end site.
Note that its use requires a (dummy) student ID, and course scores for CS111, ENGL112, and BUSA161

## Live app
(https://rulebook-in-your-pocket.lovable.app/)

## Test table
| # | Inputs (ID, score cs111, engl112, busa161) | Python output (Python IDLE) | Lovable App output |
|---|----------------------------|------------------------|------------|
| 1 | 12345, 75, 80, 65 | B PASS, A PASS, C PASS, Avg score 73.33%, Avg Grade B, Aca St CLEAR |B PASS, A PASS, C PASS, Avg score 73.33%, Avg, Grade B, Aca St CLEAR |
| 2 | 12345, 50, 50, 50 | D PASS, D PASS, D PASS, Avg score 50.0%, Avg Grade D, Aca St CLEAR |D PASS, D PASS, D PASS, Avg score 50.0%, Avg Grade D, Aca St CLEAR |
| 3 | 12345, 85, 85, 85 |A+ PASS, A+ PASS, A+ PASS, Avg score 85.0%, Avg Grade A+, Aca St CLEAR |A+ PASS, A+ PASS, A+ PASS, Avg score 85.0%, Avg Grade A+, Aca St CLEAR|
| 4 | 12345, 30, 70, 80 |E FAIL,  B PASS, A PASS, Avg score 60.0%, Avg Grade C, Aca St CRITICAL |E FAIL,  B PASS, A PASS, Avg score 60.0%, Avg Grade C, Aca St CRITICAL |
| 5 | 12345, -5, 70, 80 |Enter valid Introduction to Computing Information Systems percentage score, B PASS, A PASS, Recheck scores entered to see average score and academic standing  |Enter valid Introduction to Computing Information Systems percentage score, B PASS, A PASS, Recheck scores entered to see average score and academic standing |
| 6 | 12345, 56a, 60, 30 | ValueError: could not convert string to float: '56a' (did not prompt for rest of the scores) | Did not display results, instead displayed each score must be a number | 
| 7 | 12345, 67.4, 84.999, 45 | C PASS, A PASS, E FAIL, Avg score 65.8%, Avg Grade C, Aca St CRITICAL |  C PASS, A PASS, E FAIL, Avg score 65.8%, Avg Grade C, Aca St CRITICAL|
| 8 | 12345,  34%, 67%, 100% | ValueError: could not convert string to float: '34%' (did not run rest of the program) | Did not display results, instead displayed each score must be a number |

## Reflection
Instead of a sequential prompting style where it prompts an ID before the first course score etc, it allows me to fill in all the information at once. Aside that, the app's functions stay true to the code. During testing, I found no differences between the two outputs. The AI titled the webpage "Semester 1 Grade Checker", added a "Show Results" button and displayed "Each score must be a number" unprompted,  which helped make the site more interactive and aesthetically pleasing. The target users are students. However, an allowance for the variety of courses a student could take is needed to make it more accessible and useful to more students. *When I asked it to run as PyScript, it worked.
