import datetime

# Global data stores
users = {}  # username: password
posts = []  # List of dictionaries for posts

# Register new users
def register():
    print("\n------ Register ------")
    while True:
        username = input("Choose a username: ").strip()
        if username in users:
            print("Username already exists. Try a different one.")
        elif username == "":
            print("Username cannot be blank.")
        else:
            break

    while True:
        password = input("Choose a password: ").strip()
        if password == "":
            print("Password cannot be blank.")
        else:
            break

    users[username] = password
    print("Registration successful! You can now log in.\n")

# Login function
def login():
    print("\n------ Login ------")
    for _ in range(3):
        username = input("Username: ").strip()
        password = input("Password: ").strip()
        if users.get(username) == password:
            print("Login successful!\n")
            return username
        else:
            print("Invalid credentials. Try again.\n")
    print("Too many failed attempts. Exiting.")
    exit()

# Create a new post
def create_post(author):
    print("\n------ Create Post ------")
    title = input("Title: ").strip()
    description = input("Description: ").strip()
    if not title or not description:
        print("Title and Description cannot be blank.")
        return
    date_input = input("Enter date (or leave blank): ").strip()
    date = date_input if date_input else datetime.datetime.now().strftime("%Y-%m-%d")
    post = {
        "author": author,
        "title": title,
        "description": description,
        "date": date
    }
    posts.append(post)
    print("Post created successfully!\n")

# View all posts
def view_posts():
    print("\n--- All Posts ---")
    if not posts:
        print("No posts available.\n")
        return
    for idx, post in enumerate(posts, 1):
        print(f"\nPost #{idx}")
        print(f"Author     : {post['author']}")
        print(f"Title      : {post['title']}")
        print(f"Date       : {post['date']}")
        print(f"Description: {post['description']}")
        print("-" * 30)

# Search posts by username
def search_by_username():
    print("\n------ Search Posts by Username ------")
    search_user = input("Enter username to search: ").strip()
    found = [p for p in posts if p['author'] == search_user]
    if not found:
        print("No posts found for this user.\n")
        return
    for idx, post in enumerate(found, 1):
        print(f"\nPost #{idx}")
        print(f"Author     : {post['author']}")
        print(f"Title      : {post['title']}")
        print(f"Date       : {post['date']}")
        print(f"Description: {post['description']}")
        print("-" * 30)

# Main menu
def main():
    while True:
        print("\n----- Welcome to PostBoard -----")
        print("1. Register")
        print("2. Login")
        print("3. Exit")
        choice = input("Choose an option: ").strip()

        if choice == '1':
            register()
        elif choice == '2':
            user = login()
            user_menu(user)
        elif choice == '3':
            print("Exited Successfully!")
            break
        else:
            print("Invalid choice. Please try again.")

# Logged-in user menu
def user_menu(user):
    while True:
        print("\n----- PostBoard Menu -----")
        print("1. Create Post")
        print("2. View All Posts")
        print("3. Search Posts by Username")
        print("4. Logout")
        choice = input("Choose an option: ").strip()

        if choice == '1':
            create_post(user)
        elif choice == '2':
            view_posts()
        elif choice == '3':
            search_by_username()
        elif choice == '4':
            print("Logged out.")
            break
        else:
            print("Invalid choice. Please try again.")

# Run the program
if __name__ == "__main__":
    main()
