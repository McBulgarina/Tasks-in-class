using System;
using System.Collections.Generic;
using System.Linq;
using System.Text;
using System.Threading.Tasks;

namespace Bank
{
    internal class Controller
    {
        bool cycle = true;
        int input;

        List<BankAccount> bankAccounts = new List<BankAccount>();
        public void Controls()
        {

            while (cycle)
            {
                Console.WriteLine("Options:\n1.Create an account\n2.Deposit money\n3.Withdraw money\n4.Check balance\n5.Exit");
                input = int.Parse(Console.ReadLine());
                if (input < 0 || input > 5)
                {
                    Console.WriteLine("Invalid option, please give us your precious jewish money!");
                }
                switch (input)
                {
                    case 1:
                        AddAccount();
                        break;
                    case 2:
                        Navigator();
                        break;
                    case 3:
                        Navigator();
                        break;
                    case 4:
                        Navigator();
                        break;
                    case 5:
                        Environment.Exit(0);
                        break;
                }
            }
        }
        void AddAccount()
        {
            Console.WriteLine("Choose account type:");
            Console.WriteLine("1. Normal account");
            Console.WriteLine("2. Savings account");
            Console.WriteLine("3. Checking account");

            int choice = int.Parse(Console.ReadLine());

            Random rand = new Random();
            int id = rand.Next(10000, 100000);
            Console.Write("ID: " + id);

            Console.Write("Name: ");
            string name = Console.ReadLine();

            Console.Write("Balance: 0$");
            double balance = 0;

            BankAccount acc = null;

            switch (choice)
            {
                case 1:
                    acc = new BankAccount(id, name, balance);
                    break;

                case 2:
                    Console.Write("Interest rate: ");
                    double rate = double.Parse(Console.ReadLine());

                    acc = new SavingsAccount(id, name, balance, rate);
                    break;

                case 3:
                    Console.Write("Overdraft limit: ");
                    double limit = double.Parse(Console.ReadLine());

                    acc = new CheckingAccount(id, name, balance, limit);
                    break;
            }

            if (acc != null)
            {
                bankAccounts.Add(acc);
                Console.WriteLine("Account successfully created!");
            }
        }
        void Navigator()
        {
            Console.Write("Enter account ID: ");
            int id = int.Parse(Console.ReadLine());

            BankAccount account = bankAccounts.FirstOrDefault(
                a => a.AccountNumber == id
            );

            if (account == null)
            {
                Console.WriteLine("Account not found!");
                return;
            }

            Console.WriteLine("Account found!");
            switch (input)
            {
                case 2:
                    Console.WriteLine("Enter deposit amount: ");
                    double DA = double.Parse(Console.ReadLine());
                    account.Deposit(DA);
                    break;
                case 3:
                    account.WidthdrawMoney();
                    break;
                case 4:
                    account.DisplayInfo();
                    break;
                default:
                    return;
            }
        }
    }
}
