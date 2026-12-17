class Solution(object):
    def myPow(self, x, n):
        """
        :type x: float
        :type n: int
        :rtype: float
        """
        result = 1
        power = n

        if power < 0:
            power = -power

        while power > 0:
            if power % 2 == 1:
                result = result * x

            x = x * x
            power = power // 2

        if n < 0:
            if result == 0:
                return float("inf")
            return 1 / result

        return result