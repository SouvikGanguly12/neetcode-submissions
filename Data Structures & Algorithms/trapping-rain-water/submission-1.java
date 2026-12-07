class Solution {
    public int trap(int[] height) {
        if(height==null || height.length==0){
            return 0;
        }

        int l = 0, r = height.length-1;
        int leftmax = height[l], rightmax = height[r];
        int water = 0;

        while (l<r){
            if(leftmax<rightmax){
                l++;
                leftmax = Math.max(leftmax, height[l]);
                water += leftmax - height[l];
            }

            else{
                r--;
                rightmax = Math.max(rightmax, height[r]);
                water += rightmax - height[r];
            }
        }
        return water;
    }
}
