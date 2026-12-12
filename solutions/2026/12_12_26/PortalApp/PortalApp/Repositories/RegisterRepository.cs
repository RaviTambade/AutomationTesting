using PortalApp.Models;
using PortalApp.Repositories;
using System.Threading.Tasks;
using PortalApp.Helperss;
namespace PortalApp.Repositories;

public class RegisterRepositories : IRegisterRepository
{
    private readonly string filepath = @"C:\Users\Omkar6363\Desktop\PortalApp\Data\Register.json";

    public async Task<List<Register>> GetAllRegisterAsync(CancellationToken cancellationToken)
    {
        return await PersistManager.LoadAsync(filepath, cancellationToken);

    }

public async Task<Register> GetByUserNameAsync(string username, CancellationToken cancellationToken)    {
        List<Register> allRegisters = await GetAllRegisterAsync(cancellationToken);
        Register theRegister = null;

        for (int i = 0; i < allRegisters.Count; i++)
        {
            if (allRegisters[i].username == username)
            {
                theRegister = allRegisters[i];
                return theRegister;
            }
        }
        return theRegister;
    }

    
    public async Task<bool>CreateAsync(Register theRegister, CancellationToken cancellationToken)
    {
        bool status = false;
        List<Register>allRegister=await GetAllRegisterAsync(cancellationToken);
        allRegister.Add(theRegister);
        return await PersistManager.DumpAsync(filepath, allRegister, cancellationToken);
    }
   
}
