class Solution {
    public boolean hasDuplicate(int[] nums) {
        ArrayList<Integer> val = new ArrayList();

        for (int num : nums){
            System.out.println(num);
            if (val.contains(num)){
                return true;
            }else{
                val.add(num);
            }
        }

        return false;
    }
}
