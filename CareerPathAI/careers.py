SKILLS = ["Python", "Java", "C/C++", "HTML", "CSS", "JavaScript", "Machine Learning",
          "SQL", "Mathematics", "Communication", "Problem solving"]

# Target level (1-10) per skill, in SKILLS order. Hand-written assumptions: edit freely.
CAREERS = {
    "Software Developer": [6, 8, 7, 3, 3, 4, 2, 6, 6, 6, 9],
    "Web Developer":      [4, 3, 2, 9, 9, 9, 1, 5, 4, 6, 7],
    "Data Analyst":       [7, 2, 2, 2, 2, 2, 4, 9, 7, 8, 7],
    "Data Scientist":     [9, 2, 3, 1, 1, 2, 8, 7, 9, 7, 8],
    "ML Engineer":        [9, 4, 6, 1, 1, 2, 9, 5, 8, 5, 9],
}

# Three learning steps for each skill: basics, practice, project.
ROADMAP = {
    "Python": ["syntax, functions, OOP", "solve 30 problems", "build a data-cleaning script"],
    "Java": ["syntax and OOP", "collections and exceptions", "build a library manager"],
    "C/C++": ["pointers and memory", "STL data structures", "build a bank system"],
    "HTML": ["semantic tags and forms", "rebuild 3 page layouts", "publish a portfolio"],
    "CSS": ["box model, flexbox, grid", "responsive design", "restyle your portfolio"],
    "JavaScript": ["variables, DOM, events", "fetch and async", "build a to-do web app"],
    "Machine Learning": ["regression and classification", "scikit-learn pipelines", "train and evaluate one model"],
    "SQL": ["SELECT, WHERE, JOIN", "GROUP BY and subqueries", "analyse a public dataset"],
    "Mathematics": ["statistics and probability", "linear algebra", "apply both to a dataset"],
    "Communication": ["explain one topic weekly", "write project READMEs", "present a demo"],
    "Problem solving": ["arrays and strings", "recursion, stacks, queues", "20 timed coding problems"],
}
