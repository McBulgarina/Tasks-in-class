using System;

internal class CheckingAccount : BankAccount
{
    public double OverdraftLimit { get; }

    public CheckingAccount(int accountNumber, string name, double balance, double overdraftLimit)
        : base(accountNumber, name, balance)
    {
        OverdraftLimit = overdraftLimit;
    }

    public void ShowOverdraft()
    {
        Console.WriteLine(OverdraftLimit);
    }

    public override void Withdraw(double amount)
    {
        if (Balance - amount >= -OverdraftLimit)
        {
            Balance -= amount;
        }
        else
        {
            Console.WriteLine("Amount exceeds overdraft limit!");
        }
    }
}