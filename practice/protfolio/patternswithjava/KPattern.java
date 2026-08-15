import java.util.*;

public class Kpatterns{
    public static void main(String[] args){
        Scanner sc=new Scanner(System.in);
        int n= s sc.nextInt();
        for(int i=1;i<=n;i++){
            for(int j=n;j>=i;j--){
                System.out.print("* ");
            }
            System.out.println();
        }
        for(int i=1;i<n;i++){
            for(int j=1;j<=i+1;j++){
                System.out.print("* ");
            }
            System.out.println();
        }
    }
}