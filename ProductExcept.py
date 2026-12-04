class ProductExcept:
    def productExceptSelf(self, nums):
        n = len(nums)
        answer = [1] * n
        print(answer)


        # Pass 1: left to right, store the product of everything on the left
        left = 1
        for i in range(n):
            answer[i] = left  # write first
            left *= nums[i]  # then include this number

        # Pass 2: right to left, multiply in the product of everything on the right
        right = 1
        for i in range(n - 1, -1, -1):
            answer[i] *= right  # use first
            right *= nums[i]  # then include this number

        return answer


ProductExcept = ProductExcept()
print(ProductExcept.productExceptSelf([1,2,3,4,5]))
