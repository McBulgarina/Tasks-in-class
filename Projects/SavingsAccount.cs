internal class SavingsAccount : BankAccount
{
    public double InterestRate { get; }

    public SavingsAccount(int accountNumber, string name, double balance, double interestRate)
        : base(accountNumber, name, balance)
    {
        InterestRate = interestRate;
    }

    public void AccrueInterest()
    {
        Balance += Balance * InterestRate;
    }
}