# Working with Remote Repositories

## Keeping a Shared Grocery App Repository in Sync



**GitHub Repository:** https://github.com/Prerana2712/grocery-app



**Project:** Fresh Mart Grocery App  

**Main Branch:** main  

**Assignment Branch:** assignment/remote-sync



---



**1. Objective**



The objective of this assignment is to understand how Git and GitHub help developers manage and synchronize project files using remote repositories.



The following operations were performed:



- Pushed the local grocery application repository to GitHub.

- Cloned the GitHub repository into another local folder.

- Created a new file in the cloned repository.

- Committed and pushed the new file to GitHub.

- Pulled the latest changes into the original local repository.

- Created a separate assignment branch.



**2. Git Push Operation**



The initial grocery application was committed locally and uploaded to GitHub.



**Command used:**



```powershell

git push origin main

```



**Actual terminal output:**



```text

Enumerating objects: 4, done.

Counting objects: 100% (4/4), done.

Delta compression using up to 16 threads

Compressing objects: 100% (3/3), done.

Writing objects: 100% (3/3), 416 bytes | 416.00 KiB/s, done.

Total 3 (delta 1), reused 0 (delta 0), pack-reused 0 (from 0)

remote: Resolving deltas: 100% (1/1), completed with 1 local object.

To https://github.com/Prerana2712/grocery-app.git

   a55f657..68522b7  main -> main

```



**Result:** The changes were successfully pushed to the GitHub repository.



 **3. Git Clone Operation**



The repository was cloned into another local folder named `grocery-app-clone-proof`.



**Command used:**



```powershell

git clone https://github.com/Prerana2712/grocery-app.git grocery-app-clone-proof

```



**Actual terminal output:**



```text

Cloning into 'grocery-app-clone-proof'...

remote: Enumerating objects: 10, done.

remote: Counting objects: 100% (10/10), done.

remote: Compressing objects: 100% (9/9), done.

remote: Total 10 (delta 1), reused 10 (delta 1), pack-reused 0 (from 0)

Receiving objects: 100% (10/10), done.

Resolving deltas: 100% (1/1), done.

```



**Result:** The GitHub repository was successfully copied into another local folder.



**4. Git Pull Operation**



A file named `sync-test.txt` was created in the cloned repository, committed and pushed to GitHub.



The original repository then retrieved the latest changes using the pull command.



**Command used:**



```powershell

git pull origin main

```



**Actual terminal output:**



```text

remote: Enumerating objects: 4, done.

remote: Counting objects: 100% (4/4), done.

remote: Compressing objects: 100% (2/2), done.

remote: Total 3 (delta 1), reused 3 (delta 1), pack-reused 0 (from 0)

Unpacking objects: 100% (3/3), 396 bytes | 79.00 KiB/s, done.

From https://github.com/Prerana2712/grocery-app

 * branch            main       -> FETCH_HEAD

   a55f657..68522b7  main       -> origin/main

Updating a55f657..68522b7

Fast-forward

 sync-test.txt | 4 ++++

 1 file changed, 4 insertions(+)

 create mode 100644 sync-test.txt

```



**Result:** The original repository successfully received `sync-test.txt` from GitHub. The update was completed using a fast-forward operation.



 **5. Explanation of Origin and Main**



### Origin



`origin` is the default name given to a remote repository when a local repository is connected to GitHub.



It acts as a shortcut for the GitHub repository URL.



For example:



```powershell

git push origin main

```



This command pushes the local main branch to the remote repository named origin.



### Main



`main` is the primary branch of the repository. It contains the main version of the project.



Developers can use this branch as the stable base for their work.



For example:



```powershell

git pull origin main

```



This command retrieves the latest changes from the main branch of the remote repository named origin.



**6. Real-Life Workflow for Two Developers**



Suppose two developers, Developer A and Developer B, are working together on the same grocery application.



Step 1: Clone the repository



Both developers clone the shared GitHub repository onto their computers.



```powershell

git clone https://github.com/Prerana2712/grocery-app.git

```



**Step 2: Create separate branches**



Each developer creates a separate branch for their assigned work.



Developer A:



```powershell

git switch -c feature/product-management

```



Developer B:



```powershell

git switch -c feature/cart-management

```



**Step 3: Make changes and commit**



Each developer works on their assigned features and saves changes using meaningful commit messages.



```powershell

git add .

git commit -m "Add product management feature"

```



**Step 4: Push changes**



Each developer pushes their feature branch to GitHub.



```powershell

git push -u origin feature/product-management

```



**Step 5: Code review**



Developers create Pull Requests on GitHub. The other developer or project maintainer reviews the code before merging it into the main branch.



**Step 6: Synchronize the local repository**



After approved changes are merged into main, developers update their local main branch.



```powershell

git switch main

git pull origin main

```



They can then continue working on their feature branches using the latest project version.



### Benefits of this workflow



- Multiple developers can work on different features simultaneously.

- Changes are tracked through commits.

- Branches help keep unfinished work separate from the main project.

- Pull Requests support code review.

- GitHub provides a shared location for project files.

- Regular pulling helps developers avoid working with outdated code.



**7. Assignment Branch**



A separate branch was created for this assignment.



**Command used:**



```powershell

git switch -c assignment/remote-sync

```



The branch was verified using:



```powershell

git branch

```



The assignment documentation is maintained separately from the main branch.



 **8. Conclusion**



Through this assignment, I learned how to use Git and GitHub to manage a shared project.



I successfully performed Git push, clone and pull operations. I also understood the purpose of remote repositories, the origin name, the main branch and feature branches.



This workflow helps developers collaborate, track changes, maintain project versions and keep their local repositories synchronized with GitHub.


