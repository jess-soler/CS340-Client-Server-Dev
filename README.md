# CS340-Client-Server-Dev
Interactive animal shelter dashboard built with Python, Dash, and MongoDB, featuring a reusable CRUD module, dynamic filters, and data visualizations.

## How do you write programs that are maintainable, readable, and adaptable?
I keep database operations separate from the code that displays the results. In Project One, I wrote an AnimalShelter class with methods to create, read, update, and delete records. In Project Two, I reused its read() method for all three rescue filters, so I could change a filter without rewriting the database connection. I could also reuse the module in a reporting script that summarizes shelter outcomes without launching the dashboard.

## How do you approach a problem as a computer scientist?
I started by translating each rescue profile into specific database criteria: breed, sex, and age at outcome. Unlike earlier assignments where I could test one component on its own, this project required me to verify that MongoDB, my Python module, and the dashboard all returned the same results. For example, I knew the Mountain Rescue query matched 10 records, so when entering the full age range returned zero, I could narrow the problem to the dashboard’s age filter. For future clients, I would clarify what each data field means, test a representative query, and use its results to check the finished application.

## What do computer scientists do, and why does it matter?
Computer scientists turn practical questions into tools people can use to make decisions. My dashboard lets Grazioso Salvare staff compare records that match a rescue profile and view a selected animal’s recorded location without writing a MongoDB query. It also makes clear that the age shown is the animal’s age at outcome, which helps staff interpret a historical match without assuming the dog is currently available for training.
