using System;

internal class BankAccount
{
    public int AccountNumber { get; }
    public string Name { get; }
    public double Balance { get; protected set; }

    public BankAccount(int accountNumber, string name, double balance)
    {
        AccountNumber = accountNumber;
        Name = name;
        Balance = balance;
    }

    public void Deposit(double amount)
    {
        Balance += amount;
    }

    public virtual void Withdraw(double amount)
    {
        Balance -= amount;
    }

    public void DisplayInfo()
    {
        Console.WriteLine($"{AccountNumber}\n{Name}\n{Balance}");
    }
}