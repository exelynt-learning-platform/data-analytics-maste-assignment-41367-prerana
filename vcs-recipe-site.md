## Version control for Recipe website collaboration



1. #### What is Version Control?

&#x20;  Version control is a system that tracks changes made to files over time. It allows multiple contributors to work on the same project, maintains a history of modifications, and helps      restore previous versions whenever needed. 

&#x20;  For an opensource recipe website ,in this volunteers may be continuously adding new recipies and fixing errors  or updating the content ,so using version control we can coordinate these         contributions also prevent the work from bein lost while maintaining the history of all modifications done so far.



#### 2\. Three common problems Git solves when many contributors edit the same files.



&#x20;  a. Preventing Code Loss :- Git keeps history of each and every commit making it easier for contributors/developers to recover previous versions if files get accidentlly deleted or made incorrect changes.



&#x20;  b. Managing changes simultaneously:- Multiple developers/contributors can edit the same file simultaneously ,it identifies the potential conflicting changes and helps users to combine  them properly ,reducing the risk of overwriting each other's work.



&#x20; c. Keeping Track of Contributions:-It records who made each and every change  and when it was taken place ,it makes collaboration easier intern helps in reviewing ,auditing and understanding the project history





#### 3.Difference between Git and GitHub

|    **Git**| **GitHub**|
|-|-|
|Distributed Version control.|Cloud based platform.|
|Tracks changes locally on a computer.|Allows developers to collaborate on projects.|
|Supports branching and merging.|Provides pull requests for proposing and reviewing changes.|



&#x20;          	

#### 4.Compare centralised and distributed version control

|**Centralised Version Control**|**Distributed Version Control**|
|-|-|
|uses single central server.|Every contributor has a complete copy of the repository and its history.|
|contributors need connect to the server to access project history and perform many operations.|Most operations are performed offline.|
|A central server stores the main repository.|Every contributor has a complete local copy of the repository and its history.|
|e.g. SVN subversion	|e.g.  Git|





#### 5.Why Distributed version control is better for offline work



Distributed VCS is better ad it allows contributors to commit changes ,view history ,create branches and continue working even in offline mode .In this we can synchronize the work with the remote repository once they regain access to the internet

