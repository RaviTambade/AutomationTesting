namespace PortalApp.Services;
using PortalApp.Models;
using PortalApp.Repositories;

public class RegisterServices : IRegisterServices
{
    private IRegisterRepository _registerRepository;

    public RegisterServices(IRegisterRepository registerRepository)
    {
        _registerRepository = registerRepository;
    }

    public async Task<List<Register>> GetAllRegisterAsync(CancellationToken cancellationToken)
    {
        List<Register> registers = new List<Register>();
        registers = await _registerRepository.GetAllRegisterAsync(cancellationToken);
        return registers;
    }

    public async Task<Register> GetByUserNameAsync(string username, CancellationToken cancellationToken)
    {
        Register registers = new Register();

        registers = await _registerRepository.GetByUserNameAsync(username, cancellationToken);

        return registers;
    }

    public async Task<bool> CreateAsync(Register registers, CancellationToken cancellationToken)
    {
        return await _registerRepository.CreateAsync(registers, cancellationToken);
    }
}