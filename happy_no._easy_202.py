202. Happy Number
Easy
Topics
premium lock icon
Companies
Write an algorithm to determine if a number n is happy.

A happy number is a number defined by the following process:

Starting with any positive integer, replace the number by the sum of the squares of its digits.
Repeat the process until the number equals 1 (where it will stay), or it loops endlessly in a cycle which does not include 1.
Those numbers for which this process ends in 1 are happy.
Return true if n is a happy number, and false if not


class Solution(object):
    def squareofnumbers(self, n):
        sum=0
        while(n>0):
            dig=n%10
            sum=sum + (dig*dig)
            n=n/10
        return sum
    def isHappy(self, n):
        """
        :type n: int
        :rtype: bool

        """
        slow=n
        fast=n
        while(fast!=1):
            slow=self.squareofnumbers(slow)
            fast=self.squareofnumbers(self.squareofnumbers(fast))

            if(fast==1):
                return True

            if(slow==fast):
                return False

        return True     
