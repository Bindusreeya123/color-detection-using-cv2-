
import java.util.*;

public class HallowReverseTrianglePattern{
    public static void main(String[] args){
        Scanner sc=new Scanner(System.in);
        int n=  sc.nextInt();
        for(int i=1;i<=n;i++){
            for(int j=1;j<=i;j++){
                System.out.print("  ");
            }
            for(int j=n;j>=i;j--){  
                if(i==1 || j==i ||j==n)
                System.out.print("* ");
                else
                System.out.print("  ");
                
            }
            System.out.println();
        }
        System.out.println("Hello");
    }
}