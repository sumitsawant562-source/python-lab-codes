# Maximum users and resources
MAX_USERS = 5
MAX_RESOURCES = 5

# Initialize Access Control Matrix
matrix = [[{'read': 0, 'write': 0, 'execute': 0}
           for _ in range(MAX_RESOURCES)]
           for _ in range(MAX_USERS)]

# Function to grant permissions
def grant_permission(user, resource, r, w, x):
    matrix[user][resource]['read'] = r
    matrix[user][resource]['write'] = w
    matrix[user][resource]['execute'] = x

# Function to check access
def check_access(user, resource, operation):
    if operation == 'r' and matrix[user][resource]['read']:
        print("Read access granted")
    elif operation == 'w' and matrix[user][resource]['write']:
        print("Write access granted")
    elif operation == 'x' and matrix[user][resource]['execute']:
        print("Execute access granted")
    else:
        print("Access denied")

# Function to display matrix
def display_matrix():
    print("\nAccess Control Matrix:")
    for i in range(MAX_USERS):
        for j in range(MAX_RESOURCES):
            perms = matrix[i][j]
            print(f"[{perms['read']}{perms['write']}{perms['execute']}]", end=" ")
        print()

# Main execution
if __name__ == "__main__":
    # Assign sample permissions
    grant_permission(0, 0, 1, 1, 0)
    grant_permission(1, 2, 1, 0, 1)

    # Display matrix
    display_matrix()

    # Test access
    check_access(0, 0, 'r')
    check_access(1, 2, 'w')