from expense_tracker import ExpenseTracker


def display_menu():
    """Display the main menu options"""
    print("\n" + "="*50)
    print("   💰 Smart Expense Tracker 💰")
    print("="*50)
    print("   1. Add Expense")
    print("   2. Delete Expense")
    print("   3. View All Expenses")
    print("   4. View by Category")
    print("   5. Generate Report")
    print("   6. Exit")
    print("="*50)


def main():
    """Main application entry point"""
    tracker = ExpenseTracker()
    
    print("\n🎉 Welcome to Smart Expense Tracker!")
    print("   Manage your expenses efficiently in Euros (€)")
    
    try:
        while True:
            display_menu()
            
            choice = input("\nSelect an option (1-6): ").strip()
            
            if choice == '1':
                tracker.add_expense()
            elif choice == '2':
                tracker.delete_expense()
            elif choice == '3':
                tracker.view_all_expenses()
            elif choice == '4':
                tracker.view_by_category()
            elif choice == '5':
                tracker.generate_report()
            elif choice == '6':
                print("\n👋 Thank you for using Smart Expense Tracker!")
                print("   Goodbye!\n")
                break
            else:
                print("\n❌ Invalid option. Please select 1-6.")
    
    except KeyboardInterrupt:
        print("\n\n👋 Program interrupted. Goodbye!\n")
    
    finally:
        tracker.close()


if __name__ == "__main__":
    main()