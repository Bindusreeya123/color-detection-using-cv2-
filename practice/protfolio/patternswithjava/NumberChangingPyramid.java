import java.util.*;

public class NumberChangingPyramid{
    public static void main(String[] a){
        Scanner sc=new Scanner(System.in);
        int n=4; //sc.nextInt();
        int num=1;
        for(int i=1;i<=n;i++){
        for(int j=1;j<=i;j++){
            System.out.print(num+" ");
            num++;
        }
        System.out.println();
        }
    }
}